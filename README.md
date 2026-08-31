# AI 工具索引 V2

一个从结构化数据生成的静态 AI 工具知识库。V2 将工具记录、数据校验和网页构建分离，并删除了无来源的点赞、评分与详细价格展示。

## 当前边界

- `data/tools.json` 中 50 条记录由 V1 页面迁移而来；47 条当前工具已于 2026-08-30 至 2026-08-31 按官方页面复核，另有 Sora、AgentGPT 和误写成独立产品的“可灵相机”3 条记录已核验并归档，当前没有待核验记录。
- 后续新增但尚未逐条核验的记录仍必须标记为 `needs_verification`，网页会明确显示“待核验”。
- `source_url` 当前多数指向官网；后续核验时应填写支撑具体功能说明的官方产品页。
- 本项目不自动宣称价格、评分或功能保持最新。
- 构建时会按 90 天窗口生成 `work/verification-summary.json`，并在页面显示新鲜/过期数量；“新鲜”只表示记录的人工核验日期仍在窗口内，不证明官网可达、功能可用或产品内容没有变化。

2026-08-31 的第二批核验同步纠正了过期品牌/型号：通义千问入口更新为 Qwen Studio，文心一言入口更新为百度文心助手，DeepSeek 功能描述更新到官网当前 V4 系列；豆包仅保留官方功能说明能够直接支持的主张。

同日第三批核验覆盖 Perplexity、Midjourney、Stable Diffusion 与 OpenAI 图像工具：删除旧 Copilot、V6/V7、“完全开源免费”等缺少当前官方依据的表述，并将已退役的 DALL·E GPT 记录更新为 ChatGPT Images。

第四批核验覆盖 Ideogram、Leonardo.Ai、FLUX.2 与 Sora：FLUX 记录更新到当前 FLUX.2 系列并拆清 4B/9B 许可差异；Sora 因网页和应用端已经停止服务而标记为 `archived`，不再进入公开列表。

第五批核验覆盖 Runway、Pika、可灵与 Cursor：清除 Gen-2、Discord 起家、“最好用”等旧型号或主观表述，分别更新到 Gen-4.5、Pika 2.5、Kling AI 3.0 和 Cursor 当前 Agent 工作流。可灵当前官网未公开展示可直接复核的套餐价格，因此价格模式暂标为 `unknown`。

第六批核验覆盖 GitHub Copilot、Windsurf、Amazon Q Developer 与 Cody：补充 Copilot Free，更新 Windsurf 当前 Cognition/Devin 协作形态，记录 Amazon Q Developer IDE 插件的 2027 年退役计划，并将 Cody 从已失效的个人免费产品纠正为仍受支持的 Enterprise 产品。

第七批核验覆盖 Devin、AutoGPT、AgentGPT 与 CrewAI：Devin 修正为含 Free 的当前套餐；AutoGPT 拆清托管付费、自托管成本及 Platform/Classic 许可差异；AgentGPT 因官方仓库已于 2026-01-28 归档而退出公开列表；CrewAI 拆清 MIT 框架、免费基础云方案与企业治理平台。

第八批核验覆盖 Notion AI、腾讯混元、Gamma 与 Zapier：更新 Notion AI 当前 Agent/企业搜索和套餐边界；记录腾讯混元旧平台向 TokenHub 迁移；补齐 Gamma 的演示、文档、网站及导入导出边界；把 Zapier 从“6000+ 应用”更新为当前 AI 编排平台与 8000+ 应用生态。

第九批核验覆盖 Grammarly、ElevenLabs、Suno 与 Udio：记录 Grammarly 所属公司更名为 Superhuman 后产品仍保留，并补齐多语言建议；把 ElevenLabs 的旧“29 种语言”改为仅针对当前配音能力的 90+ 语言；删除 Suno V3 和主观评价；同时明确 Udio 当前已停用音频、视频及分轨下载。

第十批核验覆盖 Character.AI、Meta AI、Grok 与 Mistral Vibe：补充 Character.AI 未满 18 岁用户不再提供开放式 AI 聊天的安全边界；Meta AI 从旧 Llama 3 描述更新到 Muse Spark；删除 Grok 的人物归属和“幽默著称”等主观标签；并将 Mistral 的泛公司记录纠正为由 Le Chat 升级而来的当前 Vibe 产品。

第十一批核验覆盖 Llama、Poe、Pi 与秘塔AI搜索：Llama 从“完全开源”纠正为受自定义 Community License 约束的 Llama 4 开放权重模型；Poe 补齐每日免费积分、订阅和机器人/API 创建能力；Pi 删除“最注重情感”和心理健康支持等无依据主张；秘塔删除“来源可靠”结论，并按官方协议提示搜索结果仍需自行核实。

第十二批核验覆盖 360智脑、智谱清言、扣子与 Claude Artifacts：360智脑拆清模型/API 平台与 360 旗下独立消费应用；智谱清言删除“开源产品”混淆并补充本地模型仅限个人非商业使用；扣子更新为技能、智能体、工作流、应用和 AI 编程并存的当前产品；Claude Artifacts 删除“AI 时代 Figma”等主观比喻，补齐代码执行开关、发布和付费能力边界。

第十三批核验完成 ChatPDF 与最后一条旧迁移记录：ChatPDF 按官方主页和 API 文档补齐多文件、引用、格式和接口边界；“可灵相机”无法在快手当前官方资料中确认为独立产品，且与已核验的可灵 AI 主记录重复，因此纠正名称并归档，不再把推测性的相机、滤镜和社区功能公开展示。

## 数据字段

每条记录包含名称、英文名、分类、价格模式、场景、标签、简介、功能、官网、来源、核验日期和状态。正式标记 `verified` 前，必须填写 `verified_at`，并用 `evidence_urls` 保存至少一个支持当前描述的官方页面；`source_url` 必须是其中之一。

## 构建

```bash
python3 scripts/validate_data.py
python3 scripts/verification_summary.py
python3 scripts/audit_sources.py
python3 build_site.py
node --test tests/test_site_logic.mjs
python3 -m unittest discover -s tests -v
python3 scripts/package_release.py package dist --as-of 2026-08-31
python3 scripts/package_release.py verify dist
python3 run_server.py
```

然后访问 `http://localhost:8080`。兼容入口 `python3 gen_html.py` 与正式构建命令效果一致。

删除 `index.html` 后再次执行 `python3 build_site.py`，仍可从 `data/tools.json` 完整生成网站。

`package_release.py package` 在目录不存在时原子生成发布包，包含 `index.html`、浏览器实际导入的 `site_logic.mjs`、结构化数据副本和 `release-manifest.json`。清单记录每个部署文件的字节数和 SHA-256，并要求公开记录的新鲜度门禁通过；`verify` 会拒绝文件缺失、新增或内容变化。发布到 GitHub Pages 或其他静态托管时必须整体上传 `dist/` 内的文件和目录，不能只上传 HTML。重新打包前应先人工保留或移走旧 `dist/`，命令不会覆盖既有发布证据。

### GitHub Pages 发布

仓库已提供 `.github/workflows/pages.yml`：推送到 `main` 或手动运行时，先执行数据校验、Node/Python 测试和可验证发布包生成，再上传整个 `dist/` 并交给 GitHub Pages 部署。首次使用仍需维护者在仓库 Settings → Pages 中把发布来源设为 **GitHub Actions**；工作流留在本地或开发分支不等于已经触发，只有远端 Actions 成功且 Pages URL 可访问后才有线上部署证据。官方流程说明见 [GitHub Pages 自定义工作流文档](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)。

### 持续来源维护

`.github/workflows/source-maintenance.yml` 每周一 UTC 03:17 及手动触发时执行结构校验、所记录官方 URL 的 HTTP 可达性审计和 90 天人工核验日期门禁。两个 JSON 报告会作为 14 天留存的 Actions artifact 上传；即使日期门禁失败，维护者仍能下载报告查看过期清单，最后一步再让工作流明确失败。HTTP 403、超时和机器人拦截只记录为“不可达或被阻止”，不会自动把产品主张判定为错误，也不会改写 `data/tools.json` 或擅自刷新 `verified_at`。

定时工作流文件及其本地结构测试只证明维护机制已写入仓库；必须在默认分支合并、远端 Actions 实际运行并检查 artifact 后，才有远端定时执行证据。真正更新一条记录仍需维护者阅读支持具体主张的官方页面。

搜索、分类、价格和收藏组合筛选集中在 `site_logic.mjs`。生成页面以 ES module 方式直接导入这一实现，Node 测试也调用同一模块，避免测试一套、浏览器运行另一套。测试覆盖中英文及大小写搜索、名称/简介/标签/功能字段，以及分类、价格和仅收藏条件的组合结果；Python 构建测试同时固定生成页必须导入共享模块。

## 实际浏览器截图

以下截图由本地生成后的 `index.html` 通过 Playwright 驱动真实 Chrome/Chromium 采集，并由 `docs/browser-evidence.json` 记录图片尺寸、浏览器 `innerWidth`、文档 `scrollWidth`、可见条目、移动端操作区最小高度、URL 状态与 SHA-256。先执行 `npm install --ignore-scripts`，再运行 `npm run capture:evidence`；需要本机 Chrome/Chromium，也可用 `BROWSER_EVIDENCE_CHROME` 和 `BROWSER_EVIDENCE_NODE` 指定路径。

![桌面端完整目录](docs/images/catalogue-desktop.png)

![390px 移动端布局](docs/images/catalogue-mobile.png)

![视频分类与价格筛选结果](docs/images/catalogue-filtered.png)

截图清单会拒绝横向溢出、伪视口尺寸和低于 44px 的移动端操作按钮。它只证明本地页面在这三个 Chromium 视口和 URL 状态下渲染成功，不证明 GitHub Pages 已部署、公网可访问、其他浏览器兼容、物理手机行为或用户已经验收。

## 更新流程

1. 在 `data/tools.json` 新增或修改记录。
2. 使用官方产品页核验易变化信息，并更新 `source_url`、`evidence_urls`、`verified_at`、`status`。
3. 执行数据校验、新鲜度摘要、来源 URL 在线审计和单元测试；90 天以上未复核的公开记录会进入过期清单。
4. 重新生成 `index.html` 并在桌面、移动端检查搜索、筛选、收藏和对比。
5. 在版本记录中说明新增、更新、归档和仍待核验的项目。

## 隐私

收藏只保存在浏览器 `localStorage`，不会上传服务器。网站为纯静态构建，不包含账号、支付和在线数据库。

## 三类证据不要混用

- `validate_data.py` 只证明字段、日期、URL 格式和状态组合符合本项目规则。
- `verification_summary.py` 只按记录日期和窗口计算新鲜/过期计数，不会读取网页，也不证明产品信息仍然正确。
- `audit_sources.py` 只证明运行时 HTTP 可达性；403、超时或反爬也会如实记录到 `work/source-audit.json`。
- `test_site_logic.mjs` 只证明纯筛选函数和组合条件结果；它不等于目标托管平台上的浏览器兼容性、性能或真实用户验收。
- `release-manifest.json` 只证明本地发布目录内文件身份和日期门禁；它不证明已经上传、公开 URL 可访问、官网内容仍未变化或真实用户已经验收。
- `.github/workflows/pages.yml` 及其本地测试只证明发布流程已写入并满足仓库断言，不证明远端 Actions 已运行、GitHub Pages 已启用或公网地址可达。
- `.github/workflows/source-maintenance.yml` 只自动发现 URL 可达性和人工核验日期风险；它不读取并理解官网内容，不会替代人工逐条复核，也不证明远端定时任务已经运行。
- 只有维护者阅读能支撑具体功能主张的官方页面后，才可填写 `verified_at` 并把状态改为 `verified`。

网页筛选条件会同步到 URL，便于复核者共享同一搜索结果。`archived` 记录保留在数据文件中，但默认不进入公开页面。
