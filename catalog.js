'use strict';

async function refreshCatalog() {
  const repositories = new Set(['TRYX-PNP-MATHIC', 'TRYX-Collatz-Mathic',
    'TRYX-Navier-Stokes-Mathic', 'TRYX-Riemann-Mathic', 'TRYX-Research-Ledger']);
  const status = document.getElementById('catalog-status');
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 7000);
  try {
    const response = await fetch('https://raw.githubusercontent.com/TRYX-Relay/TRYX-Research-Ledger/main/papers.json?schema=2',
      {cache: 'no-cache', credentials: 'omit', signal: controller.signal});
    if (!response.ok) throw new Error('Catalog request failed');
    let entries = await response.json();
    if (Array.isArray(entries) && entries.some(row => !row.lean || !row.verification)) {
      const current = await fetch('https://api.github.com/repos/TRYX-Relay/TRYX-Research-Ledger/contents/papers.json?ref=main',
        {headers: {Accept: 'application/vnd.github.raw+json'}, credentials: 'omit', signal: controller.signal});
      if (!current.ok) throw new Error('Current edition unavailable');
      entries = await current.json();
    }
    if (!Array.isArray(entries) || entries.length !== repositories.size)
      throw new Error('Incomplete catalog');
    const papers = document.createDocumentFragment();
    for (const entry of entries) {
      if (!repositories.delete(entry.repo) || typeof entry.title !== 'string' || !entry.title.trim()
          || typeof entry.subject !== 'string' || !entry.subject.trim())
        throw new Error('Unexpected paper');
      const repo = 'https://github.com/TRYX-Relay/' + entry.repo;
      const article = document.createElement('article');
      if (entry.repo === 'TRYX-Research-Ledger') article.id = 'ym';
      const subject = document.createElement('p');
      const title = document.createElement('h2');
      const nav = document.createElement('nav');
      subject.textContent = entry.subject;
      title.textContent = entry.title;
      for (const [label, path] of [['Paper PDF', entry.paper], ['Mathic', entry.mathic], ['Lean', entry.lean], ['Verification record', entry.verification], ['Source and verification', null]]) {
        if (label !== 'Source and verification' && (typeof path !== 'string' ||
            !/^[A-Za-z0-9_. /-]+$/.test(path) || path.startsWith('/') ||
            path.split('/').some(part => !part || part === '.' || part === '..')))
          throw new Error('Invalid publication path');
        const anchor = document.createElement('a');
        anchor.href = path === null ? repo + (entry.repo === 'TRYX-Research-Ledger' ? '/tree/main/extended-duration-fields' : '') : repo + '/blob/main/' + path;
        anchor.textContent = label;
        if (path === null && entry.repo === 'TRYX-Research-Ledger') {
          const tool = document.createElement('a');
          tool.href = repo + '/raw/refs/heads/main/extended-duration-fields/YM6b_2_15_Preprint_v2.html';
          tool.textContent = 'Download YM6b 2.15';
          nav.append(tool);
        }
        nav.append(anchor);
      }
      article.append(subject, title, nav);
      papers.append(article);
    }
    document.getElementById('papers').replaceChildren(papers);
    status.textContent = 'Current GitHub catalog';
  } catch {
    status.textContent = 'GitHub catalog unavailable · showing deployment snapshot';
  } finally {
    clearTimeout(timeout);
  }
}
refreshCatalog();
