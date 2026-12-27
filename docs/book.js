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
      sampling: ['country-and-collection-year-in-atb', 'reproducing-the-counts']
    },
    '#/genomes': { clusters: ['gecco-predictions'] },
    '#/families': {
      families: ['pangenomes-protein-families-and-orthology'],
      pangenomes: ['pangenomes-and-gene-families', 'pangbank-and-ppanggolin', 'what-pangbank-counts',
        'other-representations', 'panman-and-panmap', 'alignment-and-homology'],
      clusters: ['biosynthetic-gene-clusters', 'predicted-regions-and-curated-clusters', 'gene-cluster-families'],
      inference: ['applications-to-the-catalogue-and-phylogenomics', 'identity-across-the-chosen-families',
        'linked-gene-histories', 'estimating-species-relationships', 'comparing-the-signal-of-individual-families']
    },
    '#/specialist': {
      specialist: ['clinical-and-specialist-resources'],
      clusters: ['mibig-and-compound-activity', 'mite-cross-references']
    },
    '#/design': { storage: ['storage-and-access'], inference: ['from-loci-to-trees'] },
    '#/catalogue': {
      design: ['what-belongs-in-the-catalogue'],
      storage: ['where-panman-fits', 'copies-paralogues-and-identity', 'what-would-justify-another-copy-on-disk']
    }
  };
  const renamed = {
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

// The sidebar is the single source of chapter titles and reading order.
function bookNavigation(hook) {
  hook.doneEach(function () {
    const sidebar = document.querySelector('.sidebar-nav');
    const chapters = [...sidebar.querySelectorAll('a.page-link[href^="#/"]')];
    const current = chapters.findIndex(a => a.parentElement.getAttribute('aria-current') === 'page');
    if (current < 0) return;

    // Open just the current part on arrival and close all four on the title page.
    const part = chapters[current].closest('.sidebar-nav > ul > li.group');
    const toggle = part?.querySelector('.group-toggle');
    for (const button of sidebar.querySelectorAll('.group-toggle')) {
      const expanded = button.getAttribute('aria-expanded') === 'true';
      if (expanded !== (button === toggle)) button.click();
    }
    if (!toggle) return;

    const article = document.querySelector('.markdown-section');
    if (article.querySelector('.reading-order')) return;
    const label = document.createElement('p');
    label.className = 'chapter-label';
    label.textContent = toggle.textContent + '  /  Chapter ' + current;
    article.prepend(label);

    const nav = document.createElement('nav');
    nav.className = 'reading-order';
    nav.setAttribute('aria-label', 'Chapter navigation');
    for (const step of [-1, 1]) {
      const destination = chapters[current + step];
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
