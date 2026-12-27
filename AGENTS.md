# Microbial Catalogue
Keep this as the only agent instruction file. Read [CONTEXT.md](CONTEXT.md) when resuming work and the relevant chapters of the [handbook](docs/README.md), particularly the [research decisions](docs/decisions.md), before revising the design. Check the working tree and the relevant implementation, tests and saved results. Check remote `main` before integrating changes. Preserve local work, including the ignore rule for `local/`.

Read the surrounding material before editing. Retain deliberate choices of terminology, contractions, punctuation, indentation, naming and code structure. Make local changes where possible. When creating a branch, use a descriptive name without slashes, tool names or references to assistants.
## Scientific record
Use real, attributable observations for research, examples with reported results and test fixtures. Do not generate synthetic datasets or reinstate the retired demonstration. Document projections of public records and the scope of any checks on them. Keep original values, identifiers, precision and provenance available alongside curated values.

Specify the unit of observation, eligibility criteria and denominator of every estimate. Distinguish a sample from an assembly, a locus from a sequence and an accession pair from its citations. Check release membership before combining sources. AllTheBacteria increments are additive and some exports already combine them. Verify identifier mappings and the effect of joins on counts. Preserve uncertainty, conflicting reports and the distinction between a missing assessment and an observed zero.

Separate published findings, measurements made here, proposed analyses and unresolved questions. State assumptions and limitations. Distinguish similarity, physical proximity and evidence of common ancestry. Keep copy multiplicity and alternative assignments available. Explain the sampling and family definitions behind a phylogenetic comparison, including the treatment of missing taxa, paralogy and linked histories.

Preserve published results, input revisions, checksums, queries, figures, licences and attribution. Record new experiments separately with their inputs, software, environment, methods and checks. Compare like workloads and report storage, memory and timing units. Never extrapolate local disk performance from a cloud run.
## Sources and privacy
Check the terms for the particular files being used. Public access alone does not establish permission to redistribute. Cite the primary publication and the exact distribution used, explaining what each establishes. Respect access denials, including earlier denials at OSF. Avoid repeated requests and use authorised alternatives. Keep private correspondence, supplied papers and their conversions, credentials, personal information and material without redistribution rights outside Git.
## Handbook and writing
Write for researchers in microbial genomics, including readers new to the software. The review of public resources must stand on its own. Explain the proposed catalogue in Part II, keep software instructions and empirical results in Part III, and give the reasons for research decisions in Part IV. Keep operational handover notes here and in `CONTEXT.md`.
### Organisation
Organise documentation, code dependencies and comments as a shallow tree. Give each topic one parent. Avoid cycles and duplicate explanations. Link principally to a parent or its children. Keep cross-references for cases where readers need the original evidence or a specific prerequisite. A reader should be able to follow a chapter without visiting its siblings.

Limit a group to four children and documentation to four levels. Regroup related material when a fifth would be needed. Increase detail with depth. Give each level a useful introduction. Prefer improving an existing chapter. List each chapter once in [the sidebar](docs/_sidebar.md) in reading order. Keep the title page brief.

Preserve information when reorganising the book. Check the revision against the original for lost explanations, qualifications, references, figures, tables and examples. Update links to moved material and preserve published bookmarks. Keep assets local for offline reading.
### Academic prose
Use UK English for spelling, grammar, punctuation and units. Write natural, precise prose and preserve the author’s voice. Define specialised terms when introducing them and repeat a technical term when a synonym would blur its meaning. Prefer a concrete verb and an explicit relationship to a string of nouns or a heavily qualified phrase.

Use the active voice when the actor matters. Write “we” where the researchers’ actions are relevant. Use the passive when the actor is obvious or immaterial. Avoid giving methods, results or data human agency merely to force an active sentence.

Let each paragraph develop one idea. Split dense sentences and vary their length according to the argument. Explain the connection between observations, including a qualification or example where it helps the reader. When shortening prose, remove repetition first. Move secondary detail to the relevant subsection. Preserve the information and keep the syntax easy to read.

Avoid invented labels, promotional claims, repeated sentence openings, empty signposting and lists used for rhythm. State the relevant property directly. Use contrasts when the distinction matters scientifically.
### Markdown and notation
Write Markdown compatible with Obsidian. Keep each prose paragraph on one source line. Preserve paragraph breaks elsewhere and respect the layout of code, tables and verbatim text. Use short headings without blank lines immediately before or after them. Leave a blank line after a Markdown table to close it. In other formats avoid extra vertical space around headings.

Use `$...$` for inline mathematics and `$$` on separate lines for display equations, without surrounding blank lines. Avoid backslash delimiters unless requested. Prefer short expressions inline, place related expressions alongside one another when legible and reserve boxes for cases that need emphasis. Check readability in both Markdown and Docsify.
### Methods and examples
Start a method with the problem, inputs and interpretation. Explain assumptions, algorithm, cost, API, failure modes and limitations at the appropriate depth. Put a short, commented and tested example beside the relevant explanation. Keep implementation contracts near the code. Update callers, tests, examples and migration guidance together when changing an interface.
## Software and verification
Follow nearby Python and SQL conventions in `pilot/` for library calls, comments, return values, errors and file organisation. In new code or LaTeX without a precedent, aim for about 120 columns and two spaces per indentation level where the language permits. Keep the CLI and Python API consistent. Explain non-obvious choices in comments. Preserve validation before publication, immutable snapshots, restart after interruption and offline reuse. Separate temporary scratch space from persistent output. Respect laptop memory, thread and disk constraints. Measure the benefit before adding dependencies or concurrency.

Give any new Conda environment a descriptive, hyphenated name that identifies the project. Use the [documented environment](docs/quickstart.md#install). From the repository root run `python -m unittest discover -s tests -v` with the virtual environment active. Check relevant CLI and Python examples against actual outputs. For changes to the handbook, serve `docs/` locally and check navigation, anchors, search, figures and tables on narrow and wide screens, including under the Pages project path. Never replace a published report during a test.

Update [CONTEXT.md](CONTEXT.md) when implementation status, evidence or outstanding work changes. Keep the reasoning, alternatives and conditions for reconsideration in the relevant public chapter. Summarise checks and limitations without adding a separate report unless requested.
