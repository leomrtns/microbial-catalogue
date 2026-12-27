// Preserve bookmarks from before the handbook was divided into chapters.
function resolveBookmark() {
  const [path, query] = location.hash.split('?');
  const params = new URLSearchParams(query);
  const id = params.get('id');
  if (!id) return;

  const moves = {
    '#/': {
      introduction: ['the-database-review'],
      quickstart: ['microbial-catalogue', 'metadata-pilot', 'choose-the-input', 'trace-a-result', 'current-scope']
    },
    '#/databases': {
      databases: ['microbial-databases'],
      results: ['country-and-collection-year-in-atb', 'reproducing-the-counts']
    },
    '#/genomes': {
      clusters: ['gecco-predictions'],
      inventories: ['estimating-archive-size'],
      results: ['representation-of-surveillance-studies']
    },
    '#/logan': { inventories: ['counting-the-cost-of-membership'] },
    '#/metagenomes': { inventories: ['reading-an-environmental-catalogue'] },
    '#/pangenomes': { inventories: ['what-pangbank-counts'] },
    '#/sampling': {
      results: ['country-and-collection-year-in-atb', 'reproducing-the-counts',
        'country-coverage-by-collection-year', 'check-the-comparison-offline']
    },
    '#/results': { results: ['validation-status'] },
    '#/research': { research: ['what-the-neighbours-can-tell-us'] },
    '#/families': {
      families: ['pangenomes-protein-families-and-orthology'],
      pangenomes: ['pangenomes-and-gene-families', 'pangbank-and-ppanggolin',
        'other-representations', 'panman-and-panmap', 'alignment-and-homology'],
      inventories: ['what-pangbank-counts'],
      clusters: ['biosynthetic-gene-clusters', 'predicted-regions-and-curated-clusters', 'gene-cluster-families'],
      inference: ['applications-to-the-catalogue-and-phylogenomics', 'identity-across-the-chosen-families',
        'linked-gene-histories', 'estimating-species-relationships', 'comparing-the-signal-of-individual-families']
    },
    '#/specialist': {
      inventories: ['country-and-year-in-the-documentation'],
      specialist: ['clinical-and-specialist-resources'],
      clusters: ['mibig-and-compound-activity', 'mite-cross-references']
    },
    '#/design': { results: ['what-a-link-counts'], storage: ['storage-and-access'], inference: ['from-loci-to-trees'] },
    '#/catalogue': {
      design: ['what-belongs-in-the-catalogue'],
      storage: ['where-panman-fits', 'copies-paralogues-and-identity', 'what-would-justify-another-copy-on-disk']
    }
  };
  const renamed = {
    'what-the-neighbours-can-tell-us': 'comparing-copies-by-the-order-of-neighbouring-genes',
    'validation-status': 'empirical-studies',
    'the-database-review': 'microbial-genomics',
    'microbial-catalogue': 'run-the-pilot',
    'choose-the-input': 'choose-a-small-input',
    'microbial-databases': 'coverage-access-and-reuse',
    'pangenomes-protein-families-and-orthology': 'gene-families-and-orthology',
    'clinical-and-specialist-resources': 'clinical-microbiology-and-surveillance',
    'applications-to-the-catalogue-and-phylogenomics': 'phylogenomic-inference'
  };
  const target = Object.keys(moves[path] || {}).find(name => moves[path][name].includes(id));
  if (!target) return;
  params.set('id', renamed[id] || id);
  history.replaceState(history.state, '', '#/' + target + '?' + params);
}

resolveBookmark();
window.addEventListener('hashchange', resolveBookmark);

// Docsify uses a query in the hash, so CSS :target cannot identify the cited work.
function markReference() {
  document.querySelector('#references ~ p.cited')?.classList.remove('cited');
  const id = new URLSearchParams(location.hash.split('?')[1]).get('id');
  if (id?.startsWith('ref-')) document.getElementById(id)?.closest('p')?.classList.add('cited');
}
window.addEventListener('hashchange', markReference);

// Reuse the sidebar titles and reading order throughout the handbook.
function bookNavigation(hook, vm) {
  hook.doneEach(function () {
    markReference();
    const sidebar = document.querySelector('.sidebar-nav');
    const chapters = [...sidebar.querySelectorAll('a.page-link[href^="#/"]')];
    const current = chapters.findIndex(a => a.parentElement.getAttribute('aria-current') === 'page');
    if (current < 0) {
      document.title = vm.config.name;
      return;
    }

    // Docsify omits link title attributes on touch screens.
    const active = chapters[current];
    document.title = active.textContent + ' - ' + vm.config.name;
    active.scrollIntoView({block: 'nearest', behavior: 'instant'});

    const article = document.querySelector('.markdown-section');
    if (article.querySelector('.reading-order')) return;
    const label = document.createElement('p');
    label.className = 'chapter-label';
    const number = active.textContent.split('.')[0];
    const part = active.closest('.sidebar-nav > ul > li.group');
    const partTitle = part.querySelector(':scope > p').textContent;
    label.textContent = /^[A-Z]$/.test(number) ? 'Appendix ' + number : 'Part ' + partTitle + ' · Chapter ' + number;
    article.prepend(label);

    const nav = document.createElement('nav');
    nav.className = 'reading-order';
    nav.setAttribute('aria-label', 'Chapter navigation');
    for (const step of [-1, 1]) {
      // The book title already links home, outside the chapter list.
      const destination = current === 0 && step === -1
        ? document.querySelector('.app-name-link')
        : chapters[current + step];
      if (!destination) continue;
      const a = document.createElement('a');
      a.href = destination.getAttribute('href');
      a.rel = step < 0 ? 'prev' : 'next';
      a.textContent = step < 0 ? '← ' + destination.textContent : destination.textContent + ' →';
      nav.append(a);
    }
    article.append(nav);
  });
}
