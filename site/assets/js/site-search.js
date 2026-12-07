const form = document.querySelector('#site-search');
const input = document.querySelector('#search-query');
const searchStatus = document.querySelector('#search-status');
const results = document.querySelector('#search-results');
let pages;
let request = 0;

async function search() {
  const id = ++request;
  const terms = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  results.replaceChildren();
  searchStatus.textContent = terms.length ? 'Searching…' : '';
  if (!terms.length) return;

  try {
    pages ??= await fetch(form.dataset.index).then(response => {
      if (!response.ok) throw new Error('Search index unavailable');
      return response.json();
    });
    if (id !== request) return;

    const matches = [];
    for (const page of pages) {
      const title = page.title.toLowerCase();
      const body = page.text.toLowerCase();
      if (!terms.every(term => title.includes(term) || body.includes(term))) continue;
      const score = terms.filter(term => title.includes(term)).length;
      matches.push({ page, score, start: body.indexOf(terms[0]) });
    }
    matches.sort((a, b) => b.score - a.score);
    searchStatus.textContent = matches.length ? `${matches.length} page(s) found` : 'No pages found.';
    for (const { page, start } of matches) {
      const item = document.createElement('li');
      const link = document.createElement('a');
      link.href = form.dataset.base + page.url;
      link.textContent = page.title;
      const excerpt = document.createElement('p');
      const offset = Math.max(0, start - 45);
      excerpt.textContent = (offset ? '…' : '') + page.text.slice(offset, offset + 160) +
        (page.text.length > offset + 160 ? '…' : '');
      item.append(link, excerpt);
      results.append(item);
    }
  } catch {
    if (id === request) searchStatus.textContent = 'Search is unavailable. Please try again.';
  }
}

input.value = new URLSearchParams(location.search).get('q') || '';
form.addEventListener('submit', event => {
  event.preventDefault();
  const url = new URL(location.href);
  url.searchParams.set('q', input.value.trim());
  history.replaceState(null, '', url);
  search();
});
if (input.value) search();
