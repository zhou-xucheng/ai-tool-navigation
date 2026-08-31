# Release notes

## V2.0.0-dev — 2026-08-31

- 新增每周来源维护工作流：校验目录、记录官方 URL 可达性、计算 90 天核验新鲜度，并将两个 JSON 报告留存为 14 天 artifact；新鲜度失败后仍保留诊断报告再阻断工作流。
- 自动审计只报告 HTTP 状态、超时或机器人拦截，不会把不可达等同于主张错误，不会自动修改记录或刷新人工核验日期；本地工作流测试也不冒充远端定时执行证据。
- 新增三张可复现浏览器证据图：桌面完整目录、390px 移动端和可共享筛选态；清单绑定 PNG SHA-256、真实 `innerWidth`、`scrollWidth`、条目数和 URL 状态。
- 修复窄屏卡片与操作区适配，移动端保留官网、收藏和对比并纵向排列，操作触控区至少 44px；采集器发现横向溢出或伪视口会直接失败。
- 截图和布局指标只证明本地 Chromium 渲染，不冒充物理设备、Safari/Firefox、GitHub Pages 公网部署或用户验收。
- 新增 GitHub Pages 官方自定义工作流：推送 `main` 或手动触发后，先校验、测试、打包并复核 `dist/`，再上传和部署；最小权限及部署环境按官方 Pages 流程设置。
- 新增工作流结构测试，固定 action 版本、权限与“先验包后上传”顺序；本地通过不冒充远端 Actions 运行、Pages 启用或公网可达证明。
- 新增可验证静态发布包：原子输出 HTML、共享筛选模块、结构化数据副本和 SHA-256 清单；验包会拒绝缺失、额外或被改动的文件。
- 发布包生成前强制通过公开记录新鲜度门禁，且明确本地清单不等于 GitHub Pages 上传、公开可达或用户验收证明。
- 搜索、分类、价格和收藏组合筛选抽离为 `site_logic.mjs`；生成页面与自动化测试直接共用同一实现，避免页面逻辑与测试样例漂移。
- 新增 4 项 Node 测试，覆盖名称、英文名、简介、标签、功能字段的中英文搜索，以及分类、价格和仅收藏的组合筛选；Python 构建测试固定页面必须导入共享模块。
- 新增可重复的新鲜度摘要：按指定 `as_of` 日期和默认 90 天窗口统计公开、归档、已核验、待核验、过期记录，并列出过期项目；当前固定验收为 47 条公开记录全部新鲜、3 条归档、0 条待核验。
- 静态构建会写出 `work/verification-summary.json` 并在页面显示新鲜/过期计数；日期门禁不冒充官网可达性或产品内容未变化证明。
- 完成最后 2 条迁移记录核验：ChatPDF 按官方主页/API 文档更新；“可灵相机”因无独立官方产品证据且与可灵 AI 主记录重复而归档，公开目录现为 47 / 47 条已核验。
- 删除“可灵相机”旧记录中创意滤镜、拍摄编辑、社区分享和“代表产品”等无官方依据的主张；归档记录保留纠错证据，不再进入页面。
- 完成第 5–8 条高频记录的官方来源复核：通义千问（Qwen Studio）、百度文心助手、豆包、DeepSeek。
- 移除或改写缺少当前官方证据的旧表述，包括 Qwen2.5、文心一言旧入口、豆包“完全免费/千万级智能体”和 DeepSeek V2/R1 主版本描述。
- 将无法从所列官方页面直接确认的价格模式标为 `unknown`；DeepSeek 按“免费网页端 + 付费 API”记为 `free+paid`。
- 每条已核验记录均填写 `verified_at`、`source_url` 和 `evidence_urls`，网页由结构化数据重新生成。
- 完成第 9–12 条记录的官方来源复核：Perplexity、Midjourney、Stable Diffusion 与 ChatGPT Images。
- 按官方文档将 Midjourney 默认版本更新为 V8.2，将 Stable Diffusion 的使用边界改为 Community/Enterprise 许可，并删除“完全开源免费”的笼统结论。
- 将过期的 DALL-E 记录更新为 ChatGPT Images；明确官方 DALL·E GPT 已于 2026-08-30 退役，并补充当前 GPT-Image-2 API 模型证据。
- 完成第 13–16 条记录的官方来源复核：Ideogram、Leonardo.Ai、FLUX.2 与 Sora。
- 删除“文字渲染最强”“游戏资产专精”“质量最高开源模型”“电影级”等无法由当前官方资料客观证明的表述。
- 按官方退役说明归档 Sora：网页和应用端已于 2026-04-26 停止服务，API 计划于 2026-09-24 停止；公开目录不再把它作为可用工具展示。
- 完成第 17–20 条记录的官方来源复核：Runway、Pika、可灵与 Cursor。
- 将旧 Gen-2/Gen-3、Discord 社区和主观排名表述更新为当前官方可证的 Gen-4.5、Pika 2.5、Kling AI 3.0、Cursor Agent/Tab/云端代理能力；Cursor 官网由 `cursor.sh` 迁移到 `cursor.com`。
- 可灵官网当前套餐信息无法在未登录的官方页面直接复核，因此价格模式暂标为 `unknown`，不沿用旧价格结论。
- 完成第 21–24 条记录的官方来源复核：GitHub Copilot、Windsurf、Amazon Q Developer 与 Cody。
- Copilot 价格模式修正为免费加付费；Windsurf 更新到 Cognition 旗下并整合 Devin 的当前形态；Amazon Q Developer 补充 IDE 插件 2027-04-30 停止支持的迁移提醒。
- 删除 Cody“开源免费可商用”的错误表述：个人 Free/Pro 与 Enterprise Starter 已于 2025-07-23 停止，当前目录只描述仍受支持的 Cody Enterprise。
- 完成第 25–28 条记录的官方来源复核：Devin、AutoGPT、AgentGPT 与 CrewAI。
- Devin 价格模式修正为免费加付费；AutoGPT 不再笼统写成“完全开源免费”，改为托管付费、自托管无许可费以及 Platform/Classic 混合许可边界。
- AgentGPT 官方仓库已于 2026-01-28 归档并转为只读，记录改为 `archived`；CrewAI 更新为 MIT 框架、免费基础云方案与定制 Enterprise 平台并存。
- 完成第 29–32 条记录的官方来源复核：Notion AI、腾讯混元、Gamma 与 Zapier。
- Notion AI 更新为 Agent、企业搜索、研究和会议纪要的当前形态；腾讯混元明确旧平台迁移 TokenHub 及一次性免费资源包/付费 API 边界。
- Gamma 补齐文档、网站、导入文本重排和多格式导出；Zapier 更新为包含 Zaps、Tables、Forms、MCP 的 AI 编排平台及 8,000+ 应用生态。
- 完成第 33–36 条记录的官方来源复核：Grammarly、ElevenLabs、Suno 与 Udio；当前公开工具共 34 条已核验，另有 2 条已核验归档。
- Grammarly 补充 Superhuman 品牌变更与多语言建议；ElevenLabs 删除旧“语音克隆支持 29 种语言”表述，改为配音能力支持 90+ 语言并拆清免费/付费授权。
- Suno 删除 V3 和“革命性”等过期或主观描述，并按生成时套餐说明商业使用边界；Udio 明确当前音频、视频和 stems 下载均已停用。
- 完成第 37–40 条记录的官方来源复核：Character.AI、Meta AI、Grok 与 Mistral Vibe；当前公开工具共 38 条已核验，另有 2 条已核验归档。
- Character.AI 补充未满 18 岁用户停止开放式 AI 聊天的边界；Meta AI 更新为 Muse Spark 和部分市场的研究/任务能力，因官网没有可直接复核的统一套餐结论而将价格模式标为 `unknown`。
- Grok 删除旧 Grok-3、人物归属和“幽默著称”等过时或主观表述，更新到 Build、Automations 与 Grok 4.5；Mistral 记录从泛指模型公司改为由 Le Chat 更名升级的 Vibe 工作与编程代理。
- 完成第 41–44 条记录的官方来源复核：Llama、Poe、Pi 与秘塔AI搜索；当前公开工具共 42 条已核验，另有 2 条已核验归档，剩余 6 条待核验。
- Llama 更新为 Llama 4 Scout/Maverick 并明确自定义 Community License；Poe 补齐每日免费积分、订阅与 API 机器人；Pi 删除心理健康支持和主观排名；秘塔删除“来源可靠”保证并补充官方结果核实边界。
- 完成第 45–48 条记录的官方来源复核：360智脑、智谱清言、扣子（Coze）与 Claude Artifacts；当前公开工具共 46 条已核验，另有 2 条已核验归档，只剩 2 条待核验。
- 360智脑拆清开放平台与独立消费应用；智谱清言删除“开源产品”误导并记录本地模型个人非商业边界；扣子更新到 AI 编程与多 Agent 形态；Claude Artifacts 删除主观类比并补齐套餐、发布、MCP 与存储边界。

### 证据边界

- “已核验”表示维护者在核验日期阅读了所列官方页面，并不保证产品在此日期之后不会变化。
- URL 可达性审计只证明请求结果，不等于页面内容、功能可用性、价格或账号权限验证。
