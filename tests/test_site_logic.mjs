import assert from 'node:assert/strict'
import test from 'node:test'

import { filterTools, toolMatchesFilters, toolSearchText } from '../site_logic.mjs'

const tools = [
  {
    id: 1, name: '文档助手', english_name: 'Doc Helper', category: 'office',
    price_mode: 'free', summary: '总结中文文档', tags: ['写作'], features: ['PDF 问答'],
  },
  {
    id: 2, name: '代码伙伴', english_name: 'Code Mate', category: 'coding',
    price_mode: 'free+paid', summary: '辅助编程', tags: ['Agent'], features: ['仓库搜索'],
  },
  {
    id: 3, name: '图像工坊', english_name: 'Image Studio', category: 'image',
    price_mode: 'paid', summary: '生成图像', tags: ['设计'], features: ['文字渲染'],
  },
]

test('search text covers names, summaries, tags and feature claims', () => {
  const text = toolSearchText(tools[0])
  assert.match(text, /doc helper/)
  assert.match(text, /总结中文文档/)
  assert.match(text, /写作/)
  assert.match(text, /pdf 问答/)
})

test('keyword matching is case-insensitive and supports Chinese', () => {
  assert.deepEqual(filterTools(tools, { query: 'PDF' }).map(item => item.id), [1])
  assert.deepEqual(filterTools(tools, { query: '仓库' }).map(item => item.id), [2])
  assert.deepEqual(filterTools(tools, { query: 'image studio' }).map(item => item.id), [3])
})

test('category, price and favorites compose without bypassing one another', () => {
  const state = {
    query: '代码',
    category: 'coding',
    price: 'free+paid',
    favoritesOnly: true,
    favorites: new Set([2, 3]),
  }
  assert.deepEqual(filterTools(tools, state).map(item => item.id), [2])
  assert.equal(toolMatchesFilters(tools[2], state), false)
})

test('all filters and malformed collections have deterministic fallbacks', () => {
  assert.equal(filterTools(tools, { category: 'all', price: 'all' }).length, 3)
  assert.deepEqual(filterTools(null, {}), [])
  assert.doesNotThrow(() => toolSearchText({ name: '最小记录', tags: null, features: null }))
})
