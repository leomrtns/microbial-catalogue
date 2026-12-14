#!/usr/bin/env python3
"""Extract ATB samples containing a specified number of CPE gene families.

This is a command-line translation of 260811.extract_samples_from_full_ATB.ipynb.
Input files are whitespace-delimited, zstd-compressed files whose first field is
the sample identifier and whose remaining fields are ``UniRef50|hex.hex`` genes.
"""

from __future__ import annotations

import argparse
import csv
import io
import os
import sys
import tempfile
from concurrent.futures import Future, ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Iterator

try:
    import xxhash
    import zstandard as zstd
except ImportError as exc:  # pragma: no cover - exercised only with missing deps
    raise SystemExit(
        f"Missing Python package {exc.name!r}. Install dependencies with: "
        "python -m pip install xxhash zstandard"
    ) from exc


SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT_DIR = Path.home() / "local/tmp/2608.bakta_genefam_hex"
DEFAULT_GENE_FILE = SCRIPT_DIR / "260806.genes_in_CPE.csv"
DEFAULT_CPE_GENOMES_FILE = SCRIPT_DIR.parent / "260630.00.map_to_atb_assemblies.tsv"
DEFAULT_OUTPUT_FILE = SCRIPT_DIR / "260811.samples_with_cpe_genes.tsv.zst"
DEFAULT_PATTERN = "*.uniref50.tsv.zst"

_WORKER_GENES: frozenset[str] = frozenset()
_WORKER_REFERENCES: frozenset[str] = frozenset()
_WORKER_MIN_GENES = 0


@dataclass(frozen=True)
class FileStats:
    path: Path
    candidate_path: Path
    processed: int
    candidates: int


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    cpu_default = min(8, os.cpu_count() or 1)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-dir", type=Path, default=DEFAULT_INPUT_DIR,
        help=f"directory searched recursively for inputs (default: {DEFAULT_INPUT_DIR})",
    )
    parser.add_argument(
        "--input-pattern", default=DEFAULT_PATTERN,
        help=f"recursive input glob (default: {DEFAULT_PATTERN!r})",
    )
    parser.add_argument(
        "--genes", type=Path, default=DEFAULT_GENE_FILE,
        help=f"CPE gene-family CSV (default: {DEFAULT_GENE_FILE})",
    )
    parser.add_argument(
        "--cpe-genomes", type=Path, default=DEFAULT_CPE_GENOMES_FILE,
        help=f"tab-separated reference-genome table (default: {DEFAULT_CPE_GENOMES_FILE})",
    )
    parser.add_argument(
        "-o", "--output", type=Path, default=DEFAULT_OUTPUT_FILE,
        help=f"zstd output path (default: {DEFAULT_OUTPUT_FILE})",
    )
    parser.add_argument(
        "--min-gene-family-count", type=int, default=10,
        help="retain CPE gene families present in at least this many CPE genomes (default: 10)",
    )
    parser.add_argument(
        "--min-sample-genes", type=int, default=150,
        help="retain samples with at least this many selected gene occurrences (default: 150)",
    )
    parser.add_argument(
        "-j", "--workers", type=int, default=cpu_default,
        help=f"parallel input-file workers; use 1 for streaming mode (default: {cpu_default})",
    )
    parser.add_argument(
        "--compression-level", type=int, default=3,
        help="zstd output compression level (default: 3)",
    )
    return parser.parse_args(argv)


def read_cpe_genes(path: Path, min_count: int) -> frozenset[str]:
    genes: set[str] = set()
    with path.open("r", encoding="utf-8", errors="replace", newline="") as handle:
        reader = csv.reader(handle)
        next(reader, None)
        for row_number, row in enumerate(reader, start=2):
            if not row or not row[0].strip():
                continue
            if len(row) < 2:
                raise ValueError(f"{path}:{row_number}: expected at least two CSV columns")
            try:
                count = int(row[1])
            except ValueError as exc:
                raise ValueError(f"{path}:{row_number}: invalid count {row[1]!r}") from exc
            if count >= min_count:
                genes.add(row[0].strip())
    return frozenset(genes)


def read_reference_genomes(path: Path) -> frozenset[str]:
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        return frozenset(line.split("\t", 1)[0].strip() for line in handle if line.strip())


def iter_candidates(
    path: Path,
    genes: frozenset[str],
    references: frozenset[str],
    min_sample_genes: int,
) -> Iterator[tuple[str, bool, bytes]]:
    """Yield (pan-genome hash, is-reference, output line) in input order."""
    dctx = zstd.ZstdDecompressor()
    with path.open("rb") as raw_handle, dctx.stream_reader(raw_handle) as reader:
        with io.TextIOWrapper(reader, encoding="utf-8", errors="replace") as handle:
            for line in handle:
                parts = line.split()
                if len(parts) < 2:
                    continue

                sample = parts[0]
                is_reference = sample in references
                digest = xxhash.xxh3_128()
                digest.update(b"salt")
                matching_count = 0

                # Hashes are already hexadecimal: tokens can be used verbatim.
                for token in parts[1:]:
                    gene_name = token.partition("|")[0]
                    if gene_name in genes:
                        digest.update(token.encode("utf-8"))
                        digest.update(b"y")
                        matching_count += 1

                if not is_reference and matching_count < min_sample_genes:
                    continue

                pangenome_hash = f"{digest.hexdigest()}_{matching_count:x}"
                # Preserve the notebook's output shape, including its trailing tab.
                output_line = ("\t".join(parts) + "\t\n").encode("utf-8")
                yield pangenome_hash, is_reference, output_line


def _initialise_worker(
    genes: frozenset[str], references: frozenset[str], min_sample_genes: int
) -> None:
    global _WORKER_GENES, _WORKER_REFERENCES, _WORKER_MIN_GENES
    _WORKER_GENES = genes
    _WORKER_REFERENCES = references
    _WORKER_MIN_GENES = min_sample_genes


def _scan_to_candidate_file(index: int, path: Path, temp_dir: Path) -> FileStats:
    candidate_path = temp_dir / f"{index:06d}.candidates.zst"
    processed = 0
    candidates = 0
    cctx = zstd.ZstdCompressor(level=1)

    # Count lines in the same pass. iter_candidates deliberately filters malformed
    # lines, so wrap the reader locally to retain an exact processed-line count.
    dctx = zstd.ZstdDecompressor()
    with (
        path.open("rb") as raw_handle,
        dctx.stream_reader(raw_handle) as reader,
        io.TextIOWrapper(reader, encoding="utf-8", errors="replace") as handle,
        candidate_path.open("wb") as candidate_raw,
        cctx.stream_writer(candidate_raw, closefd=False) as candidate_out,
    ):
        for line in handle:
            processed += 1
            parts = line.split()
            if len(parts) < 2:
                continue
            sample = parts[0]
            is_reference = sample in _WORKER_REFERENCES
            digest = xxhash.xxh3_128()
            digest.update(b"salt")
            matching_count = 0
            for token in parts[1:]:
                if token.partition("|")[0] in _WORKER_GENES:
                    digest.update(token.encode("utf-8"))
                    digest.update(b"y")
                    matching_count += 1
            if not is_reference and matching_count < _WORKER_MIN_GENES:
                continue
            key = f"{digest.hexdigest()}_{matching_count:x}".encode("ascii")
            output_line = ("\t".join(parts) + "\t\n").encode("utf-8")
            candidate_out.write(key + b"\t" + (b"1" if is_reference else b"0") + b"\t" + output_line)
            candidates += 1
    return FileStats(path, candidate_path, processed, candidates)


def _read_candidate_file(path: Path) -> Iterator[tuple[str, bool, bytes]]:
    dctx = zstd.ZstdDecompressor()
    with path.open("rb") as raw_handle, dctx.stream_reader(raw_handle) as reader:
        buffered = io.BufferedReader(reader)
        for line in buffered:
            key, reference, output_line = line.split(b"\t", 2)
            yield key.decode("ascii"), reference == b"1", output_line


def _write_candidate(
    key: str,
    is_reference: bool,
    output_line: bytes,
    seen: set[str],
    out_handle: object,
) -> bool:
    if not is_reference and key in seen:
        return False
    seen.add(key)
    out_handle.write(output_line)  # type: ignore[attr-defined]
    return True


def collect_matching_samples(args: argparse.Namespace) -> None:
    if args.workers < 1:
        raise ValueError("--workers must be at least 1")
    if args.min_gene_family_count < 0 or args.min_sample_genes < 0:
        raise ValueError("minimum counts cannot be negative")

    input_dir = args.input_dir.expanduser().resolve()
    output = args.output.expanduser().resolve()
    genes = read_cpe_genes(args.genes.expanduser().resolve(), args.min_gene_family_count)
    references = read_reference_genomes(args.cpe_genomes.expanduser().resolve())
    paths = sorted(input_dir.rglob(args.input_pattern))
    if not paths:
        raise FileNotFoundError(f"no files matching {args.input_pattern!r} under {input_dir}")
    if output in paths:
        raise ValueError("output path is also an input path")

    output.parent.mkdir(parents=True, exist_ok=True)
    output_tmp = output.with_name(f".{output.name}.{os.getpid()}.tmp")
    processed = matched = duplicates = candidates = 0
    seen: set[str] = set()
    print(f"Read {len(genes):,} gene families and {len(references):,} reference genomes")
    print(f"Found {len(paths):,} input files; using {args.workers} worker(s)")

    try:
        cctx = zstd.ZstdCompressor(level=args.compression_level)
        with output_tmp.open("wb") as raw_out, cctx.stream_writer(raw_out, closefd=False) as out:
            if args.workers == 1:
                for index, path in enumerate(paths, start=1):
                    file_candidates = 0
                    # Sequential mode streams directly and avoids temporary files.
                    for key, is_reference, output_line in iter_candidates(
                        path, genes, references, args.min_sample_genes
                    ):
                        candidates += 1
                        file_candidates += 1
                        if _write_candidate(key, is_reference, output_line, seen, out):
                            matched += 1
                        else:
                            duplicates += 1
                    # A second line count would defeat streaming; report candidates only.
                    print(f"[{index}/{len(paths)}] {path.name}: {file_candidates:,} candidates", flush=True)
            else:
                with tempfile.TemporaryDirectory(
                    prefix=".extract-cpe-", dir=output.parent
                ) as temp_name:
                    temp_dir = Path(temp_name)
                    window = max(args.workers * 2, 1)
                    with ProcessPoolExecutor(
                        max_workers=args.workers,
                        initializer=_initialise_worker,
                        initargs=(genes, references, args.min_sample_genes),
                    ) as executor:
                        pending: dict[int, Future[FileStats]] = {}
                        next_submit = 0
                        while next_submit < min(window, len(paths)):
                            pending[next_submit] = executor.submit(
                                _scan_to_candidate_file, next_submit, paths[next_submit], temp_dir
                            )
                            next_submit += 1

                        for index in range(len(paths)):
                            stats = pending.pop(index).result()
                            processed += stats.processed
                            candidates += stats.candidates
                            for key, is_reference, output_line in _read_candidate_file(stats.candidate_path):
                                if _write_candidate(key, is_reference, output_line, seen, out):
                                    matched += 1
                                else:
                                    duplicates += 1
                            stats.candidate_path.unlink()
                            print(
                                f"[{index + 1}/{len(paths)}] {stats.path.name}: "
                                f"{stats.processed:,} lines, {stats.candidates:,} candidates; "
                                f"{matched:,} retained, {duplicates:,} duplicates total",
                                flush=True,
                            )
                            if next_submit < len(paths):
                                pending[next_submit] = executor.submit(
                                    _scan_to_candidate_file,
                                    next_submit,
                                    paths[next_submit],
                                    temp_dir,
                                )
                                next_submit += 1
        os.replace(output_tmp, output)
    except BaseException:
        output_tmp.unlink(missing_ok=True)
        raise

    processed_text = f"{processed:,}" if args.workers > 1 else "not counted in streaming mode"
    print(
        f"Done: {processed_text} lines; {candidates:,} candidates, {matched:,} retained, "
        f"{duplicates:,} duplicates. Output: {output}"
    )


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        collect_matching_samples(args)
    except (FileNotFoundError, OSError, ValueError, zstd.ZstdError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
