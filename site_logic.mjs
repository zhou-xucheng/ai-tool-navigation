export function toolSearchText(tool) {
  return [
    tool?.name,
    tool?.english_name,
    tool?.summary,
    ...(Array.isArray(tool?.tags) ? tool.tags : []),
    ...(Array.isArray(tool?.features) ? tool.features : []),
  ].filter(value => value !== null && value !== undefined).join(' ').toLocaleLowerCase()
}

export function toolMatchesFilters(tool, state = {}) {
  const query = String(state.query || '').trim().toLocaleLowerCase()
  const category = state.category || 'all'
  const price = state.price || 'all'
  const favorites = state.favorites instanceof Set ? state.favorites : new Set(state.favorites || [])
  return (!query || toolSearchText(tool).includes(query))
    && (category === 'all' || tool.category === category)
    && (price === 'all' || tool.price_mode === price)
    && (!state.favoritesOnly || favorites.has(tool.id))
}

export function filterTools(tools, state = {}) {
  return Array.isArray(tools) ? tools.filter(tool => toolMatchesFilters(tool, state)) : []
}
