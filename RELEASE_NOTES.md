# Release notes

## V2.0.0-dev — 2026-08-31

- 完成第 5–8 条高频记录的官方来源复核：通义千问（Qwen Studio）、百度文心助手、豆包、DeepSeek。
- 移除或改写缺少当前官方证据的旧表述，包括 Qwen2.5、文心一言旧入口、豆包“完全免费/千万级智能体”和 DeepSeek V2/R1 主版本描述。
- 将无法从所列官方页面直接确认的价格模式标为 `unknown`；DeepSeek 按“免费网页端 + 付费 API”记为 `free+paid`。
- 每条已核验记录均填写 `verified_at`、`source_url` 和 `evidence_urls`，网页由结构化数据重新生成。
- 完成第 9–12 条记录的官方来源复核：Perplexity、Midjourney、Stable Diffusion 与 ChatGPT Images。
- 按官方文档将 Midjourney 默认版本更新为 V8.2，将 Stable Diffusion 的使用边界改为 Community/Enterprise 许可，并删除“完全开源免费”的笼统结论。
- 将过期的 DALL-E 记录更新为 ChatGPT Images；明确官方 DALL·E GPT 已于 2026-08-30 退役，并补充当前 GPT-Image-2 API 模型证据。

### 证据边界

- “已核验”表示维护者在核验日期阅读了所列官方页面，并不保证产品在此日期之后不会变化。
- URL 可达性审计只证明请求结果，不等于页面内容、功能可用性、价格或账号权限验证。
