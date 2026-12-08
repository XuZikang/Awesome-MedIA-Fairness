export const filterKeys = ['q', 'method', 'year', 'domain', 'focus', 'attribute', 'kind', 'code', 'sort'];
export function selectPapers(papers, filters) {
  const terms = (filters.q || '').toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
  const selected = papers.filter(p => {
    const text = [p.title, p.venue, ...(p.authors || []), ...(p.tldr_en || []), ...Object.values(p.metadata).flat()].join(' ').toLocaleLowerCase();
    return terms.every(t => text.includes(t)) &&
      (!filters.method || p.method === filters.method) && (!filters.year || p.year === filters.year) &&
      (!filters.kind || p.kind === filters.kind) && (!filters.code || Boolean(p.links.Code)) &&
      (!filters.domain || p.metadata.Domain.includes(filters.domain)) &&
      (!filters.focus || p.metadata.Focus.includes(filters.focus)) &&
      (!filters.attribute || p.metadata.Attributes.includes(filters.attribute));
  });
  const date = p => [...p.publication_date.split('-'), '00', '00'].slice(0,3).join('-');
  return selected.sort((a,b) => filters.sort === 'title' ? a.title.localeCompare(b.title) :
    (filters.sort === 'oldest' ? date(a).localeCompare(date(b)) : date(b).localeCompare(date(a))) || a.title.localeCompare(b.title));
}
export function readState(search) {
  const params = new URLSearchParams(search);
  return Object.fromEntries(filterKeys.map(key => [key, key === 'code' ? params.get(key) === '1' : params.get(key) || '']));
}
export function stateQuery(state, page=1) {
  const params = new URLSearchParams();
  for (const key of filterKeys) if (state[key]) params.set(key, key === 'code' ? '1' : state[key]);
  if (page > 1) params.set('page', String(page));
  return params.toString();
}
