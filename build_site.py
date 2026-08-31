#!/usr/bin/env python3
"""Build the static AI tool catalogue from traceable JSON data."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from scripts.validate_data import load_tools, validate_tools
from scripts.verification_summary import summarize_verification, write_summary

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "tools.json"
OUTPUT_PATH = ROOT / "index.html"
SUMMARY_PATH = ROOT / "work" / "verification-summary.json"

CATEGORY_NAMES = {
    "text": "文本对话", "image": "图像生成", "video": "视频生成",
    "coding": "编程辅助", "agent": "智能体", "office": "办公效率",
    "audio": "音频语音", "plus": "综合工具", "business": "商业营销",
    "security": "安全隐私", "data": "数据分析", "design": "设计创作",
    "productivity": "效率工具",
}


def render_html(tools: list[dict]) -> str:
    verification_summary = summarize_verification(tools, as_of=date.today())
    tools = [tool for tool in tools if tool.get("status") != "archived"]
    verified_count = sum(tool.get("status") == "verified" for tool in tools)
    payload = json.dumps(tools, ensure_ascii=False).replace("</", "<\\/")
    build_date = date.today().isoformat()
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="description" content="具有来源和核验状态的 AI 工具知识库">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E⌕%3C/text%3E%3C/svg%3E">
  <title>AI 工具索引 · 可追溯知识库</title>
  <style>
    :root {{ --paper:#f4f1e8; --ink:#17201b; --muted:#68736c; --green:#174d3a; --line:#cfd4ca; --amber:#a15c17; --red:#9d2c2c; --panel:#fbfaf5; }}
    * {{ box-sizing:border-box }}
    body {{ margin:0; background:var(--paper); color:var(--ink); font-family:"Songti SC","Noto Serif CJK SC",serif; line-height:1.55 }}
    button,input,select {{ font:inherit }} button,a {{ -webkit-tap-highlight-color:transparent }}
    .shell {{ width:min(1180px,calc(100% - 32px)); margin:auto }}
    header {{ padding:48px 0 28px; border-bottom:1px solid var(--line) }}
    .eyebrow {{ color:var(--green); font:700 12px/1.2 ui-sans-serif,sans-serif; letter-spacing:.16em; text-transform:uppercase }}
    h1 {{ margin:10px 0 12px; font-size:clamp(34px,6vw,70px); line-height:1; font-weight:600; letter-spacing:-.04em }}
    .intro {{ max-width:760px; color:var(--muted); font-size:16px }}
    .notice {{ margin-top:22px; padding:12px 0; border-top:1px solid var(--line); color:var(--amber); font:600 13px/1.5 ui-sans-serif,sans-serif }}
    .toolbar {{ display:grid; grid-template-columns:minmax(240px,1fr) 190px 190px auto; gap:10px; padding:20px 0; position:sticky; top:0; z-index:10; background:color-mix(in srgb,var(--paper) 94%,transparent); backdrop-filter:blur(12px); border-bottom:1px solid var(--line) }}
    input,select {{ width:100%; border:1px solid var(--line); background:var(--panel); color:var(--ink); padding:11px 12px; border-radius:2px; outline:none }}
    input:focus,select:focus,button:focus-visible,a:focus-visible {{ outline:3px solid color-mix(in srgb,var(--green) 28%,transparent); outline-offset:2px }}
    button {{ border:1px solid var(--green); background:var(--green); color:#f8f5eb; padding:10px 14px; cursor:pointer; border-radius:2px }}
    button.secondary {{ background:transparent; color:var(--green) }} button:disabled {{ opacity:.45; cursor:not-allowed }}
    .summary {{ display:flex; justify-content:space-between; gap:16px; padding:18px 0 10px; color:var(--muted); font:13px/1.4 ui-sans-serif,sans-serif }}
    .list {{ border-top:2px solid var(--ink); margin-bottom:60px }}
    .tool {{ display:grid; grid-template-columns:58px minmax(0,1.4fr) minmax(220px,.8fr) 150px; gap:18px; align-items:start; padding:22px 4px; border-bottom:1px solid var(--line) }}
    .icon {{ font-size:28px; line-height:1 }} .title-row {{ display:flex; align-items:baseline; gap:9px; flex-wrap:wrap }}
    .title {{ border:0; padding:0; background:none; color:var(--ink); font-size:22px; font-weight:650; text-align:left }}
    .english {{ color:var(--muted); font:12px/1.4 ui-sans-serif,sans-serif }}
    .summary-text {{ margin:8px 0 0; color:#3f4943; font-size:14px }}
    .tags {{ display:flex; gap:5px; flex-wrap:wrap; margin-top:10px }} .tag {{ border:1px solid var(--line); padding:2px 6px; color:var(--muted); font:11px/1.4 ui-sans-serif,sans-serif }}
    .meta {{ color:var(--muted); font:12px/1.55 ui-sans-serif,sans-serif }} .meta strong {{ color:var(--ink) }}
    .state {{ display:inline-flex; margin-top:7px; padding:3px 6px; border:1px solid currentColor }} .pending {{ color:var(--amber) }} .verified {{ color:var(--green) }}
    .actions {{ display:grid; gap:7px }} .actions button,.actions a {{ text-align:center; font:12px/1.3 ui-sans-serif,sans-serif; padding:8px; text-decoration:none }}
    .actions a {{ border:1px solid var(--line); color:var(--green); background:var(--panel) }}
    .empty {{ padding:60px 0; color:var(--muted); text-align:center }}
    .compare-bar {{ position:fixed; left:50%; bottom:18px; transform:translateX(-50%); width:min(760px,calc(100% - 28px)); background:var(--ink); color:var(--paper); padding:12px 14px; display:none; align-items:center; gap:12px; z-index:30; box-shadow:0 16px 42px #17201b33 }}
    .compare-bar.show {{ display:flex }} .compare-bar span {{ flex:1; font:13px/1.4 ui-sans-serif,sans-serif }}
    dialog {{ width:min(920px,calc(100% - 28px)); max-height:86vh; border:1px solid var(--ink); padding:0; background:var(--panel); color:var(--ink) }}
    dialog::backdrop {{ background:#17201bc2 }} .dialog-head {{ display:flex; justify-content:space-between; align-items:center; padding:18px 22px; border-bottom:1px solid var(--line) }}
    .dialog-head h2 {{ margin:0; font-size:25px }} .dialog-head button {{ background:transparent; color:var(--ink); border:0; font-size:24px }} .dialog-body {{ padding:22px; overflow:auto }}
    table {{ width:100%; border-collapse:collapse; font:13px/1.5 ui-sans-serif,sans-serif }} th,td {{ padding:10px; border:1px solid var(--line); text-align:left; vertical-align:top }} th {{ background:#e8e6dc }}
    footer {{ padding:24px 0 80px; border-top:1px solid var(--line); color:var(--muted); font:12px/1.6 ui-sans-serif,sans-serif }}
    @media (max-width:820px) {{ .toolbar {{ grid-template-columns:1fr 1fr }} .toolbar input {{ grid-column:1/-1 }} .tool {{ grid-template-columns:42px 1fr }} .tool>.meta,.tool>.actions {{ grid-column:2 }} .actions {{ grid-template-columns:1fr 1fr }} }}
    @media (max-width:520px) {{ .shell {{ width:min(100% - 20px,1180px) }} header {{ padding-top:30px }} .toolbar {{ grid-template-columns:1fr; position:static }} .toolbar input {{ grid-column:auto }} .tool {{ gap:10px; padding:18px 0 }} .summary {{ display:block }} }}
    @media (prefers-reduced-motion:reduce) {{ * {{ scroll-behavior:auto!important; transition:none!important }} }}
  </style>
</head>
<body>
  <header><div class="shell"><div class="eyebrow">Traceable AI Directory · V2</div><h1>AI 工具索引</h1><p class="intro">按用途寻找工具，也能看见每条信息的来源与核验状态。这里不展示无来源的评分、点赞或实时价格。</p><div class="notice">核验进度：{verified_count} / {len(tools)} 条已按官方来源复核；{verification_summary['stale_after_days']} 天内仍属新鲜：{verification_summary['fresh_verified_public_records']} 条，过期待复核：{verification_summary['stale_verified_public_records']} 条。日期新鲜不代表产品内容未变化。</div></div></header>
  <main class="shell">
    <div class="toolbar" aria-label="工具筛选">
      <input id="search" type="search" placeholder="搜索名称、简介或标签" aria-label="搜索工具">
      <select id="category" aria-label="分类"><option value="all">全部分类</option></select>
      <select id="price" aria-label="价格模式"><option value="all">全部价格模式</option><option value="free">免费</option><option value="free+paid">免费 + 付费</option><option value="paid">付费</option><option value="unknown">待确认</option></select>
      <button id="favorites" class="secondary" aria-pressed="false">只看收藏</button>
    </div>
    <div class="summary"><span id="count"></span><span>构建日期：{build_date}</span></div>
    <section id="list" class="list" aria-live="polite"></section>
  </main>
  <div id="compareBar" class="compare-bar"><span id="compareText"></span><button id="openCompare">对比所选</button><button id="clearCompare" class="secondary">清空</button></div>
  <dialog id="dialog"><div class="dialog-head"><h2 id="dialogTitle">工具详情</h2><button id="closeDialog" aria-label="关闭">×</button></div><div id="dialogBody" class="dialog-body"></div></dialog>
  <footer><div class="shell">数据源：<code>data/tools.json</code> · 构建：<code>python3 build_site.py</code> · 信息可能随产品更新发生变化，请以官方来源为准。</div></footer>
  <script id="tool-data" type="application/json">{payload}</script>
  <script>
    const tools=JSON.parse(document.getElementById('tool-data').textContent);
    const categoryNames={json.dumps(CATEGORY_NAMES, ensure_ascii=False)};
    const params=new URLSearchParams(location.search);
    const storedFavorites=(()=>{{try{{const value=JSON.parse(localStorage.getItem('ai-directory-favorites')||'[]');return Array.isArray(value)?value:[]}}catch{{return []}}}})();
    const state={{query:params.get('q')||'',category:params.get('category')||'all',price:params.get('price')||'all',favoritesOnly:false,favorites:new Set(storedFavorites),compare:new Set()}};
    const esc=value=>String(value??'').replace(/[&<>"']/g,ch=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[ch]));
    const byId=id=>tools.find(tool=>tool.id===Number(id));
    const statusLabel=tool=>tool.status==='verified'&&tool.verified_at?`已核验 · ${{tool.verified_at}}`:'待核验';
    const haystack=tool=>[tool.name,tool.english_name,tool.summary,...tool.tags,...tool.features].join(' ').toLowerCase();
    function filtered(){{return tools.filter(tool=>{{const q=state.query.toLowerCase();return (!q||haystack(tool).includes(q))&&(state.category==='all'||tool.category===state.category)&&(state.price==='all'||tool.price_mode===state.price)&&(!state.favoritesOnly||state.favorites.has(tool.id));}})}}
    function render(){{
      const rows=filtered(); document.getElementById('count').textContent=`显示 ${{rows.length}} / ${{tools.length}} 条工具`;
      document.getElementById('list').innerHTML=rows.length?rows.map(tool=>`<article class="tool"><div class="icon" aria-hidden="true">${{esc(tool.icon)}}</div><div><div class="title-row"><button class="title" data-detail="${{tool.id}}">${{esc(tool.name)}}</button><span class="english">${{esc(tool.english_name)}}</span></div><p class="summary-text">${{esc(tool.summary)}}</p><div class="tags">${{tool.tags.slice(0,5).map(tag=>`<span class="tag">${{esc(tag)}}</span>`).join('')}}</div></div><div class="meta"><div><strong>分类</strong> ${{esc(categoryNames[tool.category]||tool.category)}}</div><div><strong>价格模式</strong> ${{esc(tool.price_mode)}}</div><div class="state ${{tool.status==='verified'?'verified':'pending'}}">${{statusLabel(tool)}}</div></div><div class="actions"><a href="${{esc(tool.official_url)}}" target="_blank" rel="noopener noreferrer">访问官网</a><button class="secondary" data-favorite="${{tool.id}}">${{state.favorites.has(tool.id)?'取消收藏':'收藏'}}</button><button class="secondary" data-compare="${{tool.id}}" ${{state.compare.size>=3&&!state.compare.has(tool.id)?'disabled':''}}>${{state.compare.has(tool.id)?'移出对比':'加入对比'}}</button></div></article>`).join(''):'<div class="empty">没有匹配结果。试试减少筛选条件。</div>';
      const bar=document.getElementById('compareBar'); bar.classList.toggle('show',state.compare.size>0); document.getElementById('compareText').textContent=`已选 ${{state.compare.size}} / 3：${{[...state.compare].map(id=>byId(id)?.name).join('、')}}`;
    }}
    function showDetail(tool){{const sources=tool.evidence_urls?.length?tool.evidence_urls:[tool.source_url];document.getElementById('dialogTitle').textContent=tool.name;document.getElementById('dialogBody').innerHTML=`<p>${{esc(tool.summary)}}</p><h3>记录中的功能</h3><ul>${{tool.features.map(x=>`<li>${{esc(x)}}</li>`).join('')}}</ul><p><strong>核验状态：</strong>${{statusLabel(tool)}}</p><h3>官方证据</h3><ul>${{sources.map(url=>`<li><a href="${{esc(url)}}" target="_blank" rel="noopener noreferrer">${{esc(url)}}</a></li>`).join('')}}</ul><p>${{tool.status==='verified'?'以上信息按所列官方页面复核；产品仍可能在核验日期后更新。':'待核验记录仅表示从 V1 迁移，功能和价格应以官网当前信息为准。'}}</p>`;document.getElementById('dialog').showModal();}}
    function showCompare(){{const selected=[...state.compare].map(byId).filter(Boolean);document.getElementById('dialogTitle').textContent='工具对比';document.getElementById('dialogBody').innerHTML=`<div style="overflow:auto"><table><thead><tr><th>字段</th>${{selected.map(x=>`<th>${{esc(x.name)}}</th>`).join('')}}</tr></thead><tbody><tr><th>分类</th>${{selected.map(x=>`<td>${{esc(categoryNames[x.category]||x.category)}}</td>`).join('')}}</tr><tr><th>价格模式</th>${{selected.map(x=>`<td>${{esc(x.price_mode)}}</td>`).join('')}}</tr><tr><th>标签</th>${{selected.map(x=>`<td>${{x.tags.map(esc).join('、')}}</td>`).join('')}}</tr><tr><th>核验</th>${{selected.map(x=>`<td>${{statusLabel(x)}}</td>`).join('')}}</tr><tr><th>来源</th>${{selected.map(x=>`<td><a href="${{esc(x.source_url)}}" target="_blank" rel="noopener">查看</a></td>`).join('')}}</tr></tbody></table></div>`;document.getElementById('dialog').showModal();}}
    function syncUrl(){{const next=new URLSearchParams();if(state.query)next.set('q',state.query);if(state.category!=='all')next.set('category',state.category);if(state.price!=='all')next.set('price',state.price);history.replaceState(null,'',next.toString()?`?${{next}}`:location.pathname)}}
    const categories=[...new Set(tools.map(x=>x.category))].sort();document.getElementById('category').insertAdjacentHTML('beforeend',categories.map(id=>`<option value="${{esc(id)}}">${{esc(categoryNames[id]||id)}}</option>`).join(''));
    document.getElementById('search').value=state.query;document.getElementById('category').value=categories.includes(state.category)?state.category:'all';state.category=document.getElementById('category').value;document.getElementById('price').value=['free','free+paid','paid','unknown'].includes(state.price)?state.price:'all';state.price=document.getElementById('price').value;
    document.getElementById('search').addEventListener('input',event=>{{state.query=event.target.value.trim();syncUrl();render()}});document.getElementById('category').addEventListener('change',event=>{{state.category=event.target.value;syncUrl();render()}});document.getElementById('price').addEventListener('change',event=>{{state.price=event.target.value;syncUrl();render()}});
    document.getElementById('favorites').addEventListener('click',event=>{{state.favoritesOnly=!state.favoritesOnly;event.currentTarget.setAttribute('aria-pressed',state.favoritesOnly);event.currentTarget.textContent=state.favoritesOnly?'显示全部':'只看收藏';render()}});
    document.getElementById('list').addEventListener('click',event=>{{const detail=event.target.closest('[data-detail]'),fav=event.target.closest('[data-favorite]'),compare=event.target.closest('[data-compare]');if(detail)showDetail(byId(detail.dataset.detail));if(fav){{const id=Number(fav.dataset.favorite);state.favorites.has(id)?state.favorites.delete(id):state.favorites.add(id);localStorage.setItem('ai-directory-favorites',JSON.stringify([...state.favorites]));render()}}if(compare){{const id=Number(compare.dataset.compare);state.compare.has(id)?state.compare.delete(id):state.compare.add(id);render()}}}});
    document.getElementById('openCompare').addEventListener('click',showCompare);document.getElementById('clearCompare').addEventListener('click',()=>{{state.compare.clear();render()}});document.getElementById('closeDialog').addEventListener('click',()=>document.getElementById('dialog').close());document.getElementById('dialog').addEventListener('click',event=>{{if(event.target===event.currentTarget)event.currentTarget.close()}});render();
  </script>
</body>
</html>'''


def build(output: Path = OUTPUT_PATH) -> Path:
    tools = load_tools(DATA_PATH)
    errors, warnings = validate_tools(tools)
    if errors:
        raise ValueError("Data validation failed:\n" + "\n".join(errors))
    for warning in warnings:
        print(f"WARNING {warning}")
    summary = summarize_verification(tools, as_of=date.today())
    write_summary(summary, SUMMARY_PATH)
    output.write_text(render_html(tools), encoding="utf-8")
    print(
        f"Built {output} from {len(tools)} structured records; "
        f"freshness summary: {SUMMARY_PATH}"
    )
    return output


def main() -> int:
    build()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
