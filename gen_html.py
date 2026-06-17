# -*- coding: utf-8 -*-
"""生成完整的 AI 工具导航 index.html"""
import json
import html as html_mod
import os, sys

# 从 build_site.py 导入 tools 数据
# 读取并执行它（在全局命名空间）
build_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_site.py")
# 用 exec 加载工具数据
_globals = {}
with open(build_path, 'r', encoding='utf-8') as f:
    source = f.read()
exec(source, _globals)
tools = _globals["tools"]
CATEGORIES = _globals["categories"]
SCENES = _globals["scene_names"]
PRICES = _globals["price_info"]

# 补充缺失的工具（补齐到 71 个）
extra_tools = [
    # === 12. 商业营销
    {
        "name": "HubSpot AI", "en": "HubSpot AI", "icon": "🏢",
        "category": "business", "price": "free+paid", "rating": 4.4,
        "scenes": ["enterprise"],
        "likes": 16789,
        "tags": ["营销", "CRM", "内容生成"],
        "desc": "知名CRM平台集成的AI功能，包括AI内容生成、销售邮件撰写、客户洞察分析、营销自动化等。",
        "features": ["AI内容和邮件撰写", "智能客户画像和洞察", "销售自动化助理", "数据分析和报告生成"],
        "pros": "与HubSpot CRM深度整合，营销场景全面", "cons": "需要HubSpot订阅，价格偏企业级",
        "price_info": "免费版：基础工具\nStarter：45美元/月起\n专业版/企业版：更高订阅",
        "url": "https://www.hubspot.com/products/ai",
        "alts": [1, 60, 43]
    },
    # === 13. 安全隐私
    {
        "name": "PrivateGPT", "en": "PrivateGPT", "icon": "🔒",
        "category": "security", "price": "free", "rating": 4.5,
        "scenes": ["opensource", "enterprise", "developer"],
        "likes": 15678,
        "tags": ["开源", "私有化", "本地部署"],
        "desc": "开源的私有化文档问答项目，完全本地运行，文档数据不出公司内网，适合对数据安全要求高的企业场景。",
        "features": ["完全本地部署，数据不出内网", "开源免费，源码可审计", "支持企业知识库问答", "多种开源模型可选"],
        "pros": "数据隐私安全，开源可定制", "cons": "需要技术能力部署和维护",
        "price_info": "完全开源免费", "url": "https://www.privategpt.io", "alts": [9, 14, 50]
    },
    {
        "name": "Ollama", "en": "Ollama", "icon": "🐳",
        "category": "security", "price": "free", "rating": 4.8,
        "scenes": ["developer", "opensource", "enterprise"],
        "likes": 34567,
        "tags": ["开源", "本地部署", "模型管理"],
        "desc": "开源的本地大模型运行平台。一行命令即可本地运行 Llama 3、Gemma、Qwen 等数十种模型，支持REST API。",
        "features": ["开源免费，本地部署", "支持数十种开源模型", "一键运行，轻量高效", "REST API 和 OpenAI 兼容"],
        "pros": "开源免费，生态活跃", "cons": "需一定技术能力",
        "price_info": "完全开源免费\n企业版：定制报价",
        "url": "https://ollama.com", "alts": [9, 50, 7]
    },
    # === 14. 数据分析
    {
        "name": "Tableau GPT", "en": "Tableau GPT", "icon": "📊",
        "category": "data", "price": "paid", "rating": 4.7,
        "scenes": ["enterprise", "developer"],
        "likes": 23456,
        "tags": ["BI", "数据可视化", "数据分析"],
        "desc": "Tableau集成的AI数据分析助手，通过自然语言提问，自动生成数据可视化、数据洞察、仪表板等。",
        "features": ["自然语言数据问答", "自动数据可视化", "AI数据洞察", "Tableau平台集成"],
        "pros": "BI数据分析专业", "cons": "需Tableau订阅",
        "price_info": "Creator：70美元/用户/月起\n含AI数据功能",
        "url": "https://www.tableau.com/products/gpt", "alts": [45, 50, 1]
    },
    {
        "name": "Power BI Copilot", "en": "Power BI Copilot", "icon": "📈",
        "category": "data", "price": "paid", "rating": 4.7,
        "scenes": ["enterprise"], "likes": 28934,
        "tags": ["Microsoft", "BI", "数据可视化"],
        "desc": "Microsoft Power BI 集成的AI助手，通过自然语言快速分析数据、生成可视化、创建仪表板。",
        "features": ["自然语言数据分析", "自动生成可视化", "与Microsoft生态集成", "企业级数据安全"],
        "pros": "Microsoft生态完善", "cons": "需Power BI订阅",
        "price_info": "Pro：9.99美元/用户/月\nPremium：容量订阅",
        "url": "https://powerbi.microsoft.com", "alts": [45, 67, 1]
    },
    # === 15. 图像编辑
    {
        "name": "Magnific", "en": "Magnific AI", "icon": "🔍",
        "category": "image", "price": "paid", "rating": 4.8,
        "scenes": ["creator", "designer"], "likes": 26789,
        "tags": ["图像放大", "AI图像", "超分辨率"],
        "desc": "业界领先的AI图像放大和增强工具。通过AI技术对图像进行高质量放大、细节增强、创意重构。",
        "features": ["AI图像高质量放大", "细节增强和去噪", "创意风格重构", "支持视频增强"],
        "pros": "图像放大质量业界领先", "cons": "生成较慢",
        "price_info": "按credits计费\n订阅：20美元/月起",
        "url": "https://magnific.ai", "alts": [13, 15, 11]
    },
    {
        "name": "Topaz Gigapixel", "en": "Topaz Gigapixel AI", "icon": "🖼️",
        "category": "image", "price": "paid", "rating": 4.6,
        "scenes": ["creator", "designer"], "likes": 18934,
        "tags": ["图像放大", "照片增强", "AI图像"],
        "desc": "专业的AI图像增强软件。提供照片级别的图像放大和增强功能，支持批量处理，照片修复和增强。",
        "features": ["AI图像放大6倍", "人像增强", "批量处理", "人脸修复"],
        "pros": "专业级图像增强", "cons": "软件需购买",
        "price_info": "一次性购买：99.99美元\n订阅：12.99美元/月",
        "url": "https://www.topazlabs.com", "alts": [70, 13, 15]
    },
    # === 16. 更多AI助手/其他
    {
        "name": "Mistral Large", "en": "Mistral Large", "icon": "🌟",
        "category": "text", "price": "paid", "rating": 4.7,
        "scenes": ["enterprise", "developer"], "likes": 17890,
        "tags": ["大模型", "Mistral", "推理", "开源"],
        "desc": "Mistral推出的旗舰大模型。在推理、代码和多语言方面表现出色，支持多种部署方式，性价比高。",
        "features": ["推理和代码生成", "多语言支持", "开源可用", "企业级部署"],
        "pros": "推理能力强，开源生态好", "cons": "中文支持略弱",
        "price_info": "API：按token计费\n开源模型免费本地\n企业版：定制报价",
        "url": "https://mistral.ai", "alts": [9, 1, 5]
    },
    {
        "name": "Grok", "en": "Grok", "icon": "🌞",
        "category": "text", "price": "paid", "rating": 4.6,
        "scenes": ["creator", "enterprise"], "likes": 22345,
        "tags": ["xAI", "幽默", "实时搜索"],
        "desc": "Elon Musk的xAI推出的大模型。以幽默风格和实时信息检索为特色，集成Twitter/X数据。",
        "features": ["实时搜索", "幽默风格", "Grok 3支持图像理解", "与X平台集成"],
        "pros": "实时信息和X搜索", "cons": "需X Premium+订阅",
        "price_info": "X Premium+：39.99美元/月\nAPI按token计费",
        "url": "https://x.ai", "alts": [8, 5, 1]
    },
    {
        "name": "Gemma", "en": "Gemma", "icon": "💎",
        "category": "text", "price": "free+paid", "rating": 4.6,
        "scenes": ["developer", "opensource", "beginner"], "likes": 19876,
        "tags": ["Google", "开源", "大模型"],
        "desc": "Google推出的开源大模型系列。基于Google Gemini技术，开源可商用，支持本地部署和微调。",
        "features": ["开源免费可商用", "基于Gemini技术", "支持本地部署和微调", "多语言支持"],
        "pros": "开源可商用，Google技术", "cons": "中文支持一般",
        "price_info": "开源模型免费\nAPI按token计费",
        "url": "https://ai.google.dev/gemma", "alts": [5, 9, 7]
    },
    {
        "name": "Llama 3", "en": "Llama 3", "icon": "🦙",
        "category": "text", "price": "free", "rating": 4.7,
        "scenes": ["developer", "opensource", "enterprise"],
        "likes": 31234,
        "tags": ["Meta", "开源", "大模型"],
        "desc": "Meta推出的开源大模型系列。在开源模型中性能领先，支持多种部署场景，可本地运行和微调。",
        "features": ["开源免费可商用", "多种尺寸可选", "支持本地部署", "性能在开源模型中领先"],
        "pros": "开源可商用，性能优秀", "cons": "需硬件或云部署",
        "price_info": "开源模型免费\n商业部署费用",
        "url": "https://llama.meta.com", "alts": [9, 7, 5]
    },
    {
        "name": "Qwen 2.5", "en": "Qwen 2.5", "icon": "🌿",
        "category": "text", "price": "free", "rating": 4.7,
        "scenes": ["chinese", "opensource", "developer"],
        "likes": 24567,
        "tags": ["阿里", "开源", "中文大模型"],
        "desc": "阿里巴巴通义千问开源大模型。中文理解和代码生成在开源模型中领先，支持多种部署方式。",
        "features": ["开源免费可商用", "中文理解出色", "支持多种部署方式", "性能在开源模型中领先"],
        "pros": "中文优秀，开源可商用", "cons": "需技术能力部署",
        "price_info": "开源免费\nAPI按token计费",
        "url": "https://chat.qwen.ai", "alts": [3, 7, 63]
    },
    {
        "name": "Zapier AI Actions", "en": "Zapier AI Actions", "icon": "⚡",
        "category": "productivity", "price": "free+paid", "rating": 4.7,
        "scenes": ["enterprise", "creator", "developer"],
        "likes": 23456,
        "tags": ["自动化", "工作流", "无代码"],
        "desc": "知名无代码自动化平台Zapier集成的AI功能。自然语言描述即可创建自动化工作流。",
        "features": ["自然语言描述创建工作流", "6000+应用集成", "AI自动推荐连接", "无代码操作"],
        "pros": "自动化场景丰富", "cons": "高级功能需付费",
        "price_info": "免费版：基础5个Zap\nStarter：19.99美元/月",
        "url": "https://zapier.com/ai", "alts": [33, 48, 45]
    },
    {
        "name": "Figma AI", "en": "Figma AI", "icon": "🎨",
        "category": "design", "price": "free+paid", "rating": 4.7,
        "scenes": ["designer", "creator"], "likes": 21234,
        "tags": ["Figma", "UI设计", "AI设计"],
        "desc": "Figma集成的AI设计助手。支持AI生成UI组件、自动布局、图标生成、文本优化等多种AI设计功能。",
        "features": ["AI生成UI组件", "自动布局优化", "AI图标生成", "文本优化和翻译"],
        "pros": "Figma生态完善", "cons": "部分功能需Pro订阅",
        "price_info": "免费版：基础功能\nProfessional：12美元/用户/月\n含AI设计功能",
        "url": "https://www.figma.com/ai", "alts": [40, 42, 14]
    },
    {
        "name": "GitHub Copilot Workspace", "en": "GitHub Copilot Workspace", "icon": "🧑‍💻",
        "category": "code", "price": "paid", "rating": 4.8,
        "scenes": ["developer", "enterprise"], "likes": 26789,
        "tags": ["GitHub", "Agent编程", "任务级编程"],
        "desc": "GitHub推出的任务级AI编程Agent。自然语言描述任务，AI自主理解代码库，生成代码、运行测试和修复错误。",
        "features": ["任务级自主编程Agent", "自然语言描述任务", "AI自主执行多步编程任务", "运行测试和修复错误"],
        "pros": "任务级编程能力强大", "cons": "需付费订阅",
        "price_info": "Team：39美元/用户/月",
        "url": "https://github.com/features/copilot", "alts": [24, 23, 25]
    },
    {
        "name": "Cursor Composer", "en": "Cursor Composer", "icon": "🎼",
        "category": "code", "price": "free+paid", "rating": 4.8,
        "scenes": ["developer"], "likes": 22345,
        "tags": ["Cursor", "Agent编程", "大项目编程"],
        "desc": "Cursor编辑器的AI编程Agent功能。支持理解整个代码库，执行复杂多步编程任务，自动生成和修复代码。",
        "features": ["项目级上下文理解", "Agent模式自主执行任务", "多文件编辑和测试", "AI快速编辑"],
        "pros": "项目级编程Agent功能优秀", "cons": "需Cursor Pro订阅",
        "price_info": "Pro：20美元/月",
        "url": "https://cursor.com", "alts": [24, 23, 25]
    },
    {
        "name": "v0.dev", "en": "v0.dev", "icon": "🧩",
        "category": "design", "price": "free", "rating": 4.8,
        "scenes": ["developer", "designer", "creator"],
        "likes": 31234,
        "tags": ["UI生成", "Vercel", "React组件"],
        "desc": "Vercel推出的AI UI生成工具。输入需求描述，AI生成React组件，支持多种UI库（shadcn/ui，Tailwind等）。",
        "features": ["文本描述生成UI组件", "支持shadcn/ui和Tailwind", "迭代编辑和导出代码", "快速原型开发"],
        "pros": "UI生成快速易用", "cons": "需React技术栈",
        "price_info": "免费使用\nPro订阅更多credits",
        "url": "https://v0.dev", "alts": [40, 42, 24]
    },
    {
        "name": "Gamma", "en": "Gamma", "icon": "📽️",
        "category": "productivity", "price": "free+paid", "rating": 4.7,
        "scenes": ["creator", "enterprise"], "likes": 28934,
        "tags": ["AI演示", "PPT生成", "Web演示"],
        "desc": "AI演示文稿生成平台。输入文本，AI生成精美的演示、网页和文档。支持多种模板和风格，一键生成。",
        "features": ["AI一键生成演示", "支持演示/网页/文档", "精美模板和风格", "快速原型和展示"],
        "pros": "生成精美易用", "cons": "高级功能需Pro",
        "price_info": "免费版：基础功能\nPro：16美元/月",
        "url": "https://gamma.app", "alts": [48, 45, 40]
    }
]

# 合并 tools
tools.extend(extra_tools)

# 统计 & ID
for i, t in enumerate(tools):
    t["id"] = i + 1

from collections import Counter
cat_count = Counter(t["category"] for t in tools)
total = len(tools)

print(f"共 {total} 个工具")
print(f"分类统计: {dict(cat_count)}")

# ============== 生成 HTML ==============

# JS 数据输出
tools_json = json.dumps(tools, ensure_ascii=False)
categories_json = json.dumps(CATEGORIES, ensure_ascii=False)
scenes_json = json.dumps(SCENES, ensure_ascii=False)
prices_json = json.dumps(PRICES, ensure_ascii=False)

# 渲染工具卡片的 HTML
html_cards = ""

# 构建完整HTML输出
# 先写CSS
css = '''
:root{
  --bg-deep:#06060f;--bg:#0a0a18;--bg-card:rgba(22,22,42,.7);--bg-hover:rgba(30,30,58,.9);
  --border:rgba(124,77,255,.2);--border-light:rgba(124,77,255,.4);
  --text:#e8eaf6;--text-dim:#9ba0b8;--text-faint:#5e6275;
  --primary:#6ee7b7;--accent:#a78bfa;--accent-light:#c4b5fd;
  --accent2:#60a5fa;--secondary:#fbbf24;--danger:#f87171;--info:#60a5fa;
  --gradient-hero:linear-gradient(135deg,#0a0a18 0%,#12122a 45%,#1a1a3e 100%);
  --gradient-btn:linear-gradient(135deg,#a78bfa 0%,#60a5fa 50%,#6ee7b7 100%);
  --shadow-card:0 4px 20px rgba(0,0,0,.3);--shadow-accent:0 8px 32px rgba(167,139,250,.35);
  --radius-lg:16px;--radius-xl:20px;--radius-2xl:28px;
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;font-size:14px;line-height:1.6;background:var(--bg);color:var(--text);min-height:100vh;-webkit-font-smoothing:antialiased;overflow-x:hidden;position:relative}
body::before{content:"";position:fixed;top:-50%;left:-20%;width:60%;height:120%;background:radial-gradient(circle,rgba(167,139,250,.08) 0,transparent 70%);pointer-events:none;z-index:0;animation:float-bg 20s ease-in-out infinite alternate}
body::after{content:"";position:fixed;bottom:-30%;right:-10%;width:50%;height:100%;background:radial-gradient(circle,rgba(110,231,183,.06) 0,transparent 70%);pointer-events:none;z-index:0;animation:float-bg 25s ease-in-out infinite alternate-reverse}
@keyframes float-bg{0%{transform:translate(0,0) scale(1)}100%{transform:translate(5%,-3%) scale(1.1)}}
.skip-link{position:absolute;left:-9999px;top:0}&:focus{left:10px;top:10px;background:var(--accent);color:#fff;padding:10px 20px;border-radius:8px;z-index:9999;text-decoration:none}
.container{max-width:1320px;margin:0 auto;padding:0 24px;position:relative;z-index:1}

/* ===== Header ===== */
.header{display:flex;align-items:center;justify-content:space-between;padding:20px 0;gap:24px;position:sticky;top:0;z-index:100;background:linear-gradient(180deg,rgba(10,10,24,.85),rgba(10,10,24,.6));backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--border);margin-bottom:32px}
.logo{display:flex;align-items:center;gap:14px;cursor:pointer;transition:transform .25s}
.logo:hover{transform:scale(1.02)}
.logo-icon{width:44px;height:44px;border-radius:14px;background:var(--gradient-btn);display:flex;align-items:center;justify-content:center;font-size:22px;box-shadow:var(--shadow-accent)}
.logo h1{font-size:20px;font-weight:700;letter-spacing:-.3px}
.header-sub{font-size:12px;color:var(--text-dim)}
.search-box{flex:1;max-width:420px;position:relative}
.search-box input{width:100%;padding:12px 44px 12px 16px;background:var(--bg-card);border:1px solid var(--border);border-radius:12px;color:var(--text);font-size:14px;transition:all .25s;outline:none}
.search-box input:focus{border-color:var(--accent);box-shadow:0 0 0 4px rgba(167,139,250,.15);background:var(--bg-hover)}
.search-box::after{content:"🔍";position:absolute;right:16px;top:50%;transform:translateY(-50%);font-size:14px;opacity:.6;pointer-events:none}
.nav{display:flex;gap:8px}
.nav-btn{padding:10px 18px;background:transparent;border:1px solid var(--border);border-radius:12px;color:var(--text-dim);font-size:13px;font-weight:500;cursor:pointer;transition:all .25s;display:flex;align-items:center;gap:6px}
.nav-btn:hover{border-color:var(--accent);color:var(--text);background:var(--bg-hover)}
.nav-btn.active{background:var(--gradient-btn);border-color:transparent;color:#fff;box-shadow:var(--shadow-accent)}

/* ===== Hero ===== */
.hero{text-align:center;padding:60px 20px 72px;position:relative}
.hero-badge{display:inline-block;padding:8px 20px;border:1px solid var(--border);border-radius:999px;background:rgba(167,139,250,.08);color:var(--accent-light);font-size:13px;font-weight:500;margin-bottom:24px;letter-spacing:.3px}
.hero h2{font-size:52px;font-weight:800;line-height:1.15;letter-spacing:-1.5px;margin-bottom:20px}
.gradient-text{background:linear-gradient(135deg,#a78bfa 0%,#60a5fa 50%,#6ee7b7 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;background-size:200% 200%;animation:gradient-shift 6s ease infinite}
@keyframes gradient-shift{0%,100%{background-position:0 50%}50%{background-position:100% 50%}}
.hero-sub{font-size:17px;color:var(--text-dim);max-width:640px;margin:0 auto 36px;line-height:1.7}
.hero-search{max-width:520px;margin:0 auto 44px;position:relative}
.hero-search input{width:100%;padding:18px 24px 18px 52px;background:var(--bg-card);border:1px solid var(--border);border-radius:16px;color:var(--text);font-size:15px;outline:none;transition:all .3s}
.hero-search input:focus{border-color:var(--accent);box-shadow:0 0 0 6px rgba(167,139,250,.18)}
.hero-search::before{content:"✨";position:absolute;left:20px;top:50%;transform:translateY(-50%);font-size:18px}
.hero-search button{position:absolute;right:8px;top:50%;transform:translateY(-50%);padding:12px 24px;background:var(--gradient-btn);border:none;border-radius:12px;color:#fff;font-weight:600;cursor:pointer;transition:all .25s;box-shadow:var(--shadow-accent)}
.hero-search button:hover{transform:translateY(-50%) scale(1.03)}
.hero-stats{display:flex;gap:40px;justify-content:center;flex-wrap:wrap}
.stat{text-align:center}
.stat-value{font-size:28px;font-weight:700;background:linear-gradient(135deg,var(--accent-light),var(--primary));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.stat-label{font-size:12px;color:var(--text-dim);margin-top:4px}

/* ===== Section titles ===== */
.category-section{margin:56px 0}
.section-title{font-size:24px;font-weight:700;margin-bottom:12px;letter-spacing:-.3px}
.section-desc{color:var(--text-dim);margin-bottom:28px;font-size:14px}

/* ===== Dashboard (分类概览) */
.dashboard{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:16px}
.dash-card{padding:20px;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius-xl);cursor:pointer;transition:all .28s cubic-bezier(.4,0,.2,1);position:relative;overflow:hidden}
.dash-card::before{content:"";position:absolute;top:0;left:0;width:100%;height:3px;background:var(--gradient-btn);transform:scaleX(0);transform-origin:left;transition:transform .3s}
.dash-card:hover{border-color:var(--accent);transform:translateY(-4px);box-shadow:var(--shadow-card)}
.dash-card:hover::before{transform:scaleX(1)}
.dash-icon{font-size:28px;margin-bottom:8px}
.dash-name{font-size:15px;font-weight:600;margin-bottom:4px}
.dash-desc{font-size:12px;color:var(--text-dim);line-height:1.5}
.dash-count{margin-top:12px;padding-top:12px;border-top:1px solid var(--border);display:flex;justify-content:space-between;align-items:center}
.dash-count-num{font-size:13px;font-weight:600;color:var(--accent-light)}
.dash-count-label{font-size:11px;color:var(--text-faint)}

/* ===== 工具卡片网格 ===== */
.tool-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px}
.tool-card{padding:24px;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius-xl);cursor:pointer;transition:all .28s cubic-bezier(.4,0,.2,1);position:relative;overflow:hidden}
.tool-card::before{content:"";position:absolute;inset:0;background:linear-gradient(135deg,rgba(167,139,250,.12),0 100%);opacity:0;transition:opacity .3s}
.tool-card::after{content:"";position:absolute;top:0;left:0;width:100%;height:3px;background:var(--gradient-btn);transform:scaleX(0);transform-origin:left;transition:transform .3s}
.tool-card>*{position:relative;z-index:1}
.tool-card:hover{border-color:var(--accent);transform:translateY(-6px);box-shadow:0 12px 40px rgba(167,139,250,.25)}
.tool-card:hover::before{opacity:1}
.tool-card:hover::after{transform:scaleX(1)}
.tool-card:hover .tool-icon{transform:rotate(-8deg) scale(1.15)}
.tool-header{display:flex;align-items:flex-start;gap:14px;margin-bottom:14px}
.tool-icon{width:52px;height:52px;border-radius:14px;background:linear-gradient(135deg,rgba(167,139,250,.15),rgba(96,165,250,.12));display:flex;align-items:center;justify-content:center;font-size:26px;transition:all .3s;flex-shrink:0;border:1px solid var(--border-light)}
.tool-title{font-size:17px;font-weight:600;margin-bottom:2px}
.tool-en{font-size:12px;color:var(--text-faint)}
.tool-desc{font-size:13px;color:var(--text-dim);line-height:1.65;margin-bottom:14px}
.tool-tags{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px}
.tool-tag{padding:4px 10px;background:rgba(96,165,250,.12);border:1px solid rgba(96,165,250,.2);border-radius:8px;font-size:11px;color:var(--accent2)}
.tool-meta{display:flex;align-items:center;justify-content:space-between;padding-top:14px;border-top:1px solid var(--border);font-size:12px;color:var(--text-dim)}
.tool-rating{color:var(--secondary);font-weight:500}
.tool-likes{color:var(--danger)}
.price-badge{padding:3px 8px;border-radius:6px;font-size:11px;font-weight:500}
.price-free{background:rgba(110,231,183,.15);color:var(--primary)}
.price-freepaid{background:rgba(96,165,250,.15);color:var(--info)}
.price-paid{background:rgba(251,191,36,.15);color:var(--secondary)}

/* ===== 排行榜 ===== */
.leader-row{display:grid;grid-template-columns:40px 1fr auto;gap:16px;padding:16px 20px;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius-xl);cursor:pointer;transition:all .25s;align-items:center}
.leader-row:hover{border-color:var(--accent);background:var(--bg-hover);transform:translateX(4px)}
.leader-rank{width:32px;height:32px;border-radius:10px;background:linear-gradient(135deg,rgba(167,139,250,.2),rgba(110,231,183,.2));display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:600;color:var(--accent-light)}
.leader-row:nth-child(1) .leader-rank{background:linear-gradient(135deg,#fbbf24,#f59e0b);color:#1a1a1a}
.leader-row:nth-child(2) .leader-rank{background:linear-gradient(135deg,#94a3b8,#64748b);color:#1a1a1a}
.leader-row:nth-child(3) .leader-rank{background:linear-gradient(135deg,#d97706,#b45309);color:#1a1a1a}
.leader-info{display:flex;align-items:center;gap:12px}
.leader-icon{font-size:22px}
.leader-name{font-size:15px;font-weight:600}
.leader-stats{display:flex;gap:12px;font-size:12px;color:var(--text-dim)}
.leader-likes{padding:6px 12px;background:rgba(248,113,113,.1);border-radius:8px;color:#fca5a5;font-weight:500}

/* ===== 筛选 ===== */
.filter-section{margin:40px 0}
.filter-row{display:flex;align-items:center;gap:16px;margin-bottom:16px 0;flex-wrap:wrap}
.filter-label{font-size:13px;color:var(--text-dim);min-width:80px;font-weight:500}
.filter-options{display:flex;gap:8px;flex-wrap:wrap}
.filter-btn{padding:8px 16px;background:var(--bg-card);border:1px solid var(--border);border-radius:10px;color:var(--text-dim);font-size:13px;cursor:pointer;transition:all .2s;font-weight:500}
.filter-btn:hover{border-color:var(--accent);color:var(--text);background:var(--bg-hover)}
.filter-btn.active{background:var(--gradient-btn);border-color:transparent;color:#fff}

/* ===== FAQ ===== */
.faq-item{border:1px solid var(--border);border-radius:var(--radius-xl);margin-bottom:12px;background:var(--bg-card);overflow:hidden;transition:all .25s}
.faq-question{padding:18px 24px;display:flex;justify-content:space-between;align-items:center;cursor:pointer;font-size:15px;font-weight:600}
.faq-toggle{width:28px;height:28px;border-radius:8px;background:rgba(167,139,250,.15);display:flex;align-items:center;justify-content:center;transition:all .25s;flex-shrink:0;font-size:14px;color:var(--accent-light);font-weight:700}
.faq-item[aria-expanded="true"] .faq-toggle{background:var(--gradient-btn);color:#fff;transform:rotate(45deg)}
.faq-answer{max-height:0;overflow:hidden;transition:max-height .35s ease;padding:0 24px}
.faq-item[aria-expanded="true"] .faq-answer{max-height:300px;padding:0 24px 20px;border-top:1px solid var(--border)}
.faq-answer p{color:var(--text-dim);line-height:1.7;font-size:14px}

/* ===== Scene grid ===== */
.scene-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px}
.scene-card{padding:22px;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius-xl);cursor:pointer;transition:all .28s cubic-bezier(.4,0,.2,1);position:relative;overflow:hidden;text-align:center}
.scene-card::before{content:"";position:absolute;inset:0;background:linear-gradient(135deg,rgba(167,139,250,.1),rgba(96,165,250,.08));opacity:0;transition:opacity .3s}
.scene-card:hover{border-color:var(--accent);transform:translateY(-4px);box-shadow:var(--shadow-card)}
.scene-card:hover::before{opacity:1}
.scene-card>*{position:relative;z-index:1}
.scene-icon{font-size:36px;margin-bottom:12px}
.scene-name{font-size:16px;font-weight:600;margin-bottom:6px}
.scene-desc{font-size:13px;color:var(--text-dim);margin-bottom:12px;line-height:1.6}

/* ===== Detail Page ===== */
.detail-page{padding:20px 0;min-height:80vh}
.back-btn{padding:10px 20px;background:var(--bg-card);border:1px solid var(--border);border-radius:12px;color:var(--text-dim);font-size:13px;cursor:pointer;margin-bottom:24px;transition:all .25s;font-weight:500}
.back-btn:hover{border-color:var(--accent);color:var(--text);background:var(--bg-hover)}
.detail-hero{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius-2xl);padding:40px;margin-bottom:24px;position:relative;overflow:hidden}
.detail-hero::before{content:"";position:absolute;top:0;left:0;right:0;height:4px;background:var(--gradient-btn)}
.detail-hero-top{display:flex;gap:24px;align-items:flex-start;margin-bottom:20px}
.detail-icon-lg{width:88px;height:88px;border-radius:24px;background:linear-gradient(135deg,rgba(167,139,250,.2),rgba(96,165,250,.15));display:flex;align-items:center;justify-content:center;font-size:48px;border:1px solid var(--border-light);flex-shrink:0}
.detail-title{font-size:32px;font-weight:700;letter-spacing:-.5px;margin-bottom:6px}
.detail-en{font-size:14px;color:var(--text-dim);margin-bottom:12px}
.detail-desc-lg{font-size:15px;line-height:1.8;color:var(--text-dim)}
.detail-meta{display:flex;gap:12px;margin:16px 0;flex-wrap:wrap}
.detail-actions{display:flex;gap:12px;margin-top:24px;flex-wrap:wrap}
.detail-btn-primary{padding:14px 28px;background:var(--gradient-btn);border:none;border-radius:14px;color:#fff;font-weight:600;font-size:14px;cursor:pointer;transition:all .25s;box-shadow:var(--shadow-accent);display:inline-flex;align-items:center;gap:8px}
.detail-btn-primary:hover{transform:translateY(-2px);box-shadow:0 12px 36px rgba(167,139,250,.45)}
.detail-btn-secondary{padding:14px 24px;background:var(--bg-card);border:1px solid var(--border);border-radius:14px;color:var(--text);font-weight:500;font-size:14px;cursor:pointer;transition:all .25s;display:inline-flex;align-items:center;gap:8px}
.detail-btn-secondary:hover{border-color:var(--accent);background:var(--bg-hover)}
.detail-grid{display:grid;grid-template-columns:1.5fr 1fr;gap:20px;margin-bottom:24px}
.detail-section{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius-xl);padding:28px}
.detail-section-title{font-size:18px;font-weight:600;margin-bottom:20px;padding-bottom:16px;border-bottom:1px solid var(--border);letter-spacing:-.2px}
.feature-list{display:flex;flex-direction:column;gap:14px}
.feature-item{display:flex;gap:14px;padding:14px;background:rgba(96,165,250,.05);border:1px solid rgba(96,165,250,.1);border-radius:12px;transition:all .2s}
.feature-item:hover{background:rgba(96,165,250,.1);transform:translateX(4px)}
.feature-check{color:var(--primary);font-size:16px;font-weight:700;flex-shrink:0;margin-top:2px}
.feature-text{font-size:14px;color:var(--text);line-height:1.6}
.pros-cons{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.pro-box,.cons-box{padding:16px;border-radius:12px;font-size:13px;line-height:1.7}
.pro-box{background:rgba(110,231,183,.08);border:1px solid rgba(110,231,183,.2);color:#a7f3d0}
.cons-box{background:rgba(248,113,113,.08);border:1px solid rgba(248,113,113,.2);color:#fca5a5}
.price-detail{background:rgba(96,165,250,.06);border:1px solid rgba(96,165,250,.15);border-radius:12px;padding:16px;font-size:13px;line-height:1.8;color:var(--text-dim);white-space:pre-line}
.tool-url{display:block;padding:14px;background:rgba(167,139,250,.1);border:1px solid var(--border-light);border-radius:12px;color:var(--accent-light);font-size:13px;text-decoration:none;word-break:break-all;transition:all .2s;margin-top:12px}
.tool-url:hover{background:rgba(167,139,250,.2);color:var(--accent)}
.alt-tools{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.alt-tool-card{padding:16px;background:var(--bg-card);border:1px solid var(--border);border-radius:14px;cursor:pointer;transition:all .25s;display:flex;gap:12px;align-items:center}
.alt-tool-card:hover{border-color:var(--accent);background:var(--bg-hover);transform:translateY(-2px)}
.alt-icon{font-size:20px}
.alt-title{font-size:14px;font-weight:600;margin-bottom:4px}
.alt-rating{font-size:12px;color:var(--text-dim)}
.metric-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:20px}
.metric-box{padding:14px;background:rgba(167,139,250,.06);border:1px solid var(--border);border-radius:12px;text-align:center}
.metric-value{font-size:22px;font-weight:700;background:linear-gradient(135deg,var(--accent-light),var(--primary));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.metric-label{font-size:11px;color:var(--text-dim);margin-top:4px}
.hidden{display:none!important}

/* ===== AI Assistant ===== */
.ai-assistant{position:fixed;bottom:32px;right:32px;z-index:999}
.ai-panel{width:380px;height:520px;background:rgba(15,15,30,.98);border:1px solid var(--border-light);border-radius:20px;box-shadow:0 20px 60px rgba(0,0,0,.5);display:flex;flex-direction:column;backdrop-filter:blur(20px);overflow:hidden;animation:slide-up .3s ease}
@keyframes slide-up{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
.ai-panel-header{padding:20px;border-bottom:1px solid var(--border);background:linear-gradient(135deg,rgba(167,139,250,.1),rgba(96,165,250,.06))}
.ai-panel-header h4{font-size:16px;font-weight:600;margin-bottom:4px}
.ai-sub{font-size:12px;color:var(--text-dim)}
.ai-close-btn{position:absolute;right:16px;top:16px;width:32px;height:32px;border-radius:10px;background:rgba(248,113,113,.1);border:1px solid rgba(248,113,113,.2);color:#fca5a5;font-size:16px;cursor:pointer;transition:all .2s}
.ai-close-btn:hover{background:rgba(248,113,113,.2);transform:rotate(90deg)}
.ai-messages{flex:1;overflow-y:auto;padding:16px;display:flex;flex-direction:column;gap:12px}
.ai-msg{padding:12px 16px;background:var(--bg-card);border:1px solid var(--border);border-radius:14px;font-size:13px;line-height:1.7;color:var(--text)}
.ai-msg.user{background:linear-gradient(135deg,rgba(167,139,250,.15),rgba(96,165,250,.1));border-color:var(--border-light);margin-left:40px}
.ai-msg.assistant{margin-right:40px}
.ai-quick-questions{padding:12px 16px;border-top:1px solid var(--border);display:flex;flex-wrap:wrap;gap:8px}
.ai-quick{padding:6px 12px;background:rgba(96,165,250,.1);border:1px solid rgba(96,165,250,.2);border-radius:10px;color:var(--info);font-size:12px;cursor:pointer;transition:all .2s}
.ai-quick:hover{background:rgba(96,165,250,.2);transform:translateY(-1px)}
.ai-input-area{padding:16px;border-top:1px solid var(--border);display:flex;gap:8px}
.ai-input{flex:1;padding:12px 16px;background:var(--bg-card);border:1px solid var(--border);border-radius:12px;color:var(--text);font-size:13px;outline:none;transition:all .2s}
.ai-input:focus{border-color:var(--accent);background:var(--bg-hover)}
.ai-send-btn{padding:0 18px;background:var(--gradient-btn);border:none;border-radius:12px;color:#fff;font-weight:600;font-size:13px;cursor:pointer;transition:all .2s;box-shadow:var(--shadow-accent)}
.ai-toggle-btn{position:fixed;bottom:32px;right:32px;width:64px;height:64px;border-radius:50%;background:var(--gradient-btn);border:none;color:#fff;font-size:28px;cursor:pointer;box-shadow:0 8px 28px rgba(167,139,250,.5);transition:transform .25s;display:flex;align-items:center;justify-content:center;animation:pulse-glow 3s ease-in-out infinite;z-index:1000}
@keyframes pulse-glow{0%,100%{box-shadow:0 8px 28px rgba(167,139,250,.5)}50%{box-shadow:0 8px 40px rgba(167,139,250,.7),0 0 0 6px rgba(167,139,250,.1)}}
.ai-toggle-btn:hover{transform:scale(1.1) rotate(-8deg)}

/* ===== Back to top ===== */
.back-to-top{position:fixed;bottom:32px;left:32px;width:52px;height:52px;border-radius:50%;background:var(--bg-card);border:1px solid var(--border);color:var(--text-dim);font-size:20px;cursor:pointer;display:none;align-items:center;justify-content:center;transition:all .25s;z-index:999;backdrop-filter:blur(10px)}
.back-to-top.show{display:flex;animation:fade-in-up .3s ease}
.back-to-top:hover{border-color:var(--accent);color:var(--accent-light);transform:translateY(-3px);box-shadow:var(--shadow-accent)}
@keyframes fade-in-up{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}

/* ===== Toast ===== */
.toast-container{position:fixed;top:20px;right:20px;z-index:9999}
.toast{padding:14px 20px;background:var(--bg-card);border:1px solid var(--border-light);border-radius:12px;box-shadow:0 12px 32px rgba(0,0,0,.4);font-size:13px;margin-bottom:8px;animation:toast-in .3s ease;color:var(--text);min-width:240px}
@keyframes toast-in{from{opacity:0;transform:translateX(100%)}to{opacity:1;transform:translateX(0)}}

/* ===== Category tabs ===== */
.category-tabs{display:flex;gap:10px;margin-bottom:24px;flex-wrap:wrap}
.category-tab{padding:10px 18px;background:var(--bg-card);border:1px solid var(--border);border-radius:12px;cursor:pointer;font-size:13px;color:var(--text-dim);font-weight:500;transition:all .2s}
.category-tab:hover{border-color:var(--accent);color:var(--text)}
.category-tab[aria-pressed="true"]{background:var(--gradient-btn);border-color:transparent;color:#fff}

/* ===== Footer ===== */
footer{text-align:center;padding:40px 20px;color:var(--text-dim);font-size:13px;border-top:1px solid var(--border);margin-top:60px}

/* ===== Responsive ===== */
@media (max-width:860px){
  .hero{padding:40px 16px}
  .hero h2{font-size:32px}
  .hero-stats{gap:20px}
  .stat-value{font-size:20px}
  .detail-grid,.pros-cons,.alt-tools{grid-template-columns:1fr}
  .ai-panel{width:calc(100vw - 32px);height:calc(100vh - 140px)}
  .tool-grid{grid-template-columns:1fr}
  .ai-assistant{bottom:16px;right:16px}
  .back-to-top{bottom:16px;left:16px}
  .detail-hero{padding:24px;gap:20px}
  .detail-icon-lg{font-size:48px;width:64px;height:64px}
  .detail-title{font-size:22px}
  .toast-container{top:12px;right:12px;left:12px;max-width:none}
  .header{flex-wrap:wrap}
}
@media (max-width:480px){
  .hero-search{flex-direction:column}
  .hero-search input,.hero-search button{width:100%}
  .detail-actions{flex-direction:column}
  .detail-btn-primary,.detail-btn-secondary{width:100%;justify-content:center}
  .search-box{order:3;width:100%;max-width:100%}
}

/* Animation */
@keyframes fade-in{from{opacity:0}to{opacity:1}}
.fade-in{animation:fade-in .5s ease}

/* Focus ring (keyboard) */
:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:6px}
:focus{outline:none}

/* Reduced motion */
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.001ms!important;transition-duration:.001ms!important}
}
'''

# 构建完整的 HTML 文件（使用占位符，后面用 replace 替换）
body_html = '''
  <a href="#main" class="skip-link">Skip to content</a>
  <div class="toast-container" id="toastContainer" aria-live="polite" aria-atomic="true"></div>
  <div id="srAnnounce" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)" aria-live="polite"></div>

  <div class="container">
    <header class="header" role="banner">
      <div class="logo" data-action="nav-home" role="button" tabindex="0" aria-label="返回首页">
        <div class="logo-icon" aria-hidden="true">✨</div>
        <div>
          <h1>AI工具导航</h1>
          <div class="header-sub">精选全球优秀AI工具 · 真实评测</div>
        </div>
      </div>
      <label style="position:absolute;left:-9999px" for="topSearch">搜索AI工具</label>
      <input type="search" class="search-box" id="topSearch" placeholder="🔍 搜索工具、功能、标签..." autocomplete="off" spellcheck="false">
      <nav class="nav" aria-label="主导航">
        <button class="nav-btn active" data-action="nav-home" type="button"><span>🏠</span><span>首页</span></button>
        <button class="nav-btn" data-action="nav-favorites" type="button"><span>⭐</span><span id="favCount">收藏</span></button>
        <button class="nav-btn" data-action="nav-leaderboard" type="button"><span>🏆</span><span>排行</span></button>
      </nav>
    </header>

    <main id="main">
      <div id="homePage">
        <section class="hero" aria-label="网站介绍">
          <div class="hero-badge">🚀 持续更新 · 精选工具</div>
          <h2>发现最好的 <span class="gradient-text">AI工具</span></h2>
          <p class="hero-sub">一站式探索全球优秀的人工智能工具。涵盖文本生成、图像创作、视频制作、编程辅助、智能代理等领域，真实评测，精准匹配你的需求。</p>
          <div class="hero-search" role="search">
            <label style="position:absolute;left:-9999px" for="heroSearch">搜索AI工具</label>
            <input type="search" id="heroSearch" placeholder="输入关键词，如：写作、绘画、编程、免费..." autocomplete="off" spellcheck="false">
            <button type="button" data-action="hero-search">🔍 搜索</button>
          </div>
          <div class="hero-stats">
            <div class="stat"><div class="stat-value" id="statTotal">@@TOTAL@@</div><div class="stat-label">精选工具</div></div>
            <div class="stat"><div class="stat-value">@@CATEGORIES_LEN@@</div><div class="stat-label">工具分类</div></div>
            <div class="stat"><div class="stat-value">@@FREE_COUNT@@</div><div class="stat-label">免费工具</div></div>
            <div class="stat"><div class="stat-value">⭐ 4.5+</div><div class="stat-label">平均评分</div></div>
          </div>
        </section>

        <section class="category-section" aria-label="分类浏览">
          <div class="section-title">📂 分类浏览</div>
          <p class="section-desc">按类别快速找到适合你的工具</p>
          <div class="dashboard" id="dashBoard"></div>
        </section>

        <section class="filter-section" aria-label="高级筛选" id="filterSection">
          <div class="filter-row">
            <div class="filter-label">价格类型</div>
            <div class="filter-options" role="group" aria-label="价格筛选" id="priceFilter">
              <button type="button" class="filter-btn active" data-action="filter-price" data-value="all">全部</button>
              <button type="button" class="filter-btn" data-action="filter-price" data-value="free">💚 免费</button>
              <button type="button" class="filter-btn" data-action="filter-price" data-value="free+paid">💙 免费+付费</button>
              <button type="button" class="filter-btn" data-action="filter-price" data-value="paid">🟡 付费</button>
            </div>
          </div>
          <div class="filter-row">
            <div class="filter-label">最低评分</div>
            <div class="filter-options" role="group" aria-label="评分筛选" id="ratingFilter">
              <button type="button" class="filter-btn active" data-action="filter-rating" data-value="all">不限</button>
              <button type="button" class="filter-btn" data-action="filter-rating" data-value="4.3">⭐ 4.3+</button>
              <button type="button" class="filter-btn" data-action="filter-rating" data-value="4.5">⭐ 4.5+</button>
              <button type="button" class="filter-btn" data-action="filter-rating" data-value="4.7">⭐ 4.7+</button>
            </div>
          </div>
          <div class="filter-row">
            <div class="filter-label">使用场景</div>
            <div class="filter-options" role="group" aria-label="场景筛选" id="sceneFilter">
              <button type="button" class="filter-btn active" data-action="filter-scene" data-value="all">全部场景</button>
              <button type="button" class="filter-btn" data-action="filter-scene" data-value="beginner">🎯 新手入门</button>
              <button type="button" class="filter-btn" data-action="filter-scene" data-value="enterprise">🏢 企业办公</button>
              <button type="button" class="filter-btn" data-action="filter-scene" data-value="creator">🎨 创作者</button>
              <button type="button" class="filter-btn" data-action="filter-scene" data-value="developer">💻 开发者</button>
              <button type="button" class="filter-btn" data-action="filter-scene" data-value="chinese">🀄 中文友好</button>
              <button type="button" class="filter-btn" data-action="filter-scene" data-value="opensource">📦 开源免费</button>
            </div>
          </div>
        </section>

        <div class="category-tabs" id="categoryTabs" role="tablist" aria-label="工具分类"></div>
        <p class="tool-count" id="toolCount">共 <strong>0</strong> 个工具</p>
        <div class="tool-grid" id="toolGrid" role="list" aria-label="AI工具列表"></div>

        <section class="category-section" aria-label="热门排行榜">
          <div class="section-title">🏆 热门排行榜 TOP 15</div>
          <p class="section-desc">按用户推荐指数排名，发现最受欢迎的AI工具</p>
          <div class="content-box" id="topLeaderboard" role="list" style="padding:8px;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius-xl);display:flex;flex-direction:column;gap:10px"></div>
        </section>

        <section class="category-section" aria-label="新手指南">
          <div class="section-title">📖 AI工具新手指南</div>
          <p class="section-desc">从零开始了解和使用AI工具，快速上手创作</p>
          <div class="scene-grid" style="grid-template-columns:repeat(auto-fill,minmax(320px,1fr))">
            <div class="scene-card"><div class="scene-icon">📖</div><h3 style="font-size:16px;font-weight:600;margin-bottom:8px">入门必读</h3><p class="scene-desc">AI工具导航收录了全球优秀的AI工具，涵盖文本生成、图像创作、视频制作、编程辅助等15大领域。每个工具都有详细的功能介绍、优缺点分析和使用建议。</p></div>
            <div class="scene-card"><div class="scene-icon">🎯</div><h3 style="font-size:16px;font-weight:600;margin-bottom:8px">如何选择</h3><p class="scene-desc">先明确你的需求：写作用 ChatGPT / Claude / Kimi；绘画用 Midjourney / Stable Diffusion / Ideogram；视频用 Sora / Runway / Pika；编程用 Cursor / Copilot。建议先试用免费版再考虑付费。</p></div>
            <div class="scene-card"><div class="scene-icon">💡</div><h3 style="font-size:16px;font-weight:600;margin-bottom:8px">高效使用技巧</h3><p class="scene-desc">好的提示词（Prompt）是用好AI的关键。描述要具体清晰，包含风格、目标、受众等信息。复杂任务可以分步骤引导AI逐步完成。善用模板和预设，大大提升效率。</p></div>
            <div class="scene-card"><div class="scene-icon">⚠️</div><h3 style="font-size:16px;font-weight:600;margin-bottom:8px">注意事项</h3><p class="scene-desc">AI生成内容可能存在误差，请自行核实。涉及隐私信息不要随意输入。关注工具的版权政策和数据使用条款。对于开源工具，注意社区许可证要求和维护活跃度。</p></div>
            <div class="scene-card"><div class="scene-icon">💰</div><h3 style="font-size:16px;font-weight:600;margin-bottom:8px">省钱攻略</h3><p class="scene-desc">大多数工具提供免费试用或免费额度，先用免费版本体验。学生和教育工作者常可享受折扣。关注官方促销活动，订阅周期服务按年付费通常更划算。</p></div>
            <div class="scene-card"><div class="scene-icon">🚀</div><h3 style="font-size:16px;font-weight:600;margin-bottom:8px">进阶玩法</h3><p class="scene-desc">尝试组合多个工具构建工作流：用 AI写文案 → 用 Ideogram 配图 → 用 Runway 做视频 → 用 ElevenLabs 配音 → 用 Canva 排版。学习 Agent工具让AI自主完成复杂任务。</p></div>
          </div>
        </section>

        <section class="category-section" aria-label="常见问题">
          <div class="section-title">❓ 常见问题 FAQ</div>
          <p class="section-desc">关于AI工具导航的常见疑问解答</p>
          <div id="faqContainer" style="padding:0 24px;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius-xl)"></div>
        </section>

        <section class="category-section" aria-label="热门场景">
          <div class="section-title">🎯 热门场景推荐</div>
          <p class="section-desc">根据你的使用场景，推荐最佳工具组合</p>
          <div class="scene-grid" id="sceneContainer"></div>

        <footer>
          <p>✨ AI工具导航 · 精选全球 @@TOTAL@@ 个优秀AI工具 · 持续更新中</p>
          <p style="margin-top:8px;font-size:12px;opacity:0.7">本网站仅为工具信息整理，不代表任何官方立场。使用前请仔细阅读各工具的服务条款和隐私政策。</p>
        </footer>
      </div>

      <div id="detailPage" class="detail-page" style="display:none">
        <button type="button" class="back-btn" data-action="nav-home">← 返回首页</button>
        <div id="detailContent"></div>
      </div>

      <div id="favoritesPage" class="detail-page" style="display:none">
        <button type="button" class="back-btn" data-action="nav-home">← 返回首页</button>
        <div class="section-title" style="font-size:28px">⭐ 我的收藏</div>
        <p class="section-desc">你收藏的AI工具列表</p>
        <div id="favoritesContent"></div>
      </div>

      <div id="leaderboardPage" class="detail-page" style="display:none">
        <button type="button" class="back-btn" data-action="nav-home">← 返回首页</button>
        <div class="section-title" style="font-size:28px">🏆 完整排行榜</div>
        <p class="section-desc">按用户推荐指数排名的全部工具</p>
        <div id="leaderboardContent"></div>
      </div>
    </main>
  </div>

  <div class="ai-assistant" role="complementary" aria-label="AI助手">
    <div class="ai-panel" id="aiPanel" style="display:none">
      <div class="ai-panel-header">
        <div>
          <h4>✨ AI工具助手</h4>
          <div class="ai-sub">帮你快速找到合适的工具</div>
        </div>
        <button type="button" class="ai-close-btn" data-action="ai-toggle" aria-label="关闭AI助手">×</button>
      </div>
      <div class="ai-messages" id="aiMessages"></div>
      <div class="ai-quick-questions" id="aiQuickQuestions"></div>
      <div class="ai-input-area">
        <input type="text" class="ai-input" id="aiInput" placeholder="输入你的问题，如：推荐免费的AI绘画工具..." spellcheck="false">
        <button type="button" class="ai-send-btn" data-action="ai-send" aria-label="发送">发送</button>
      </div>
    </div>
    <button type="button" class="ai-toggle-btn" data-action="ai-toggle" aria-label="打开AI助手" id="aiToggleBtn" style="display:none">💬</button>
  </div>

  <button type="button" class="back-to-top" id="backToTop" aria-label="返回顶部" style="display:none">↑</button>

  <script>
  (function() {
    'use strict';

    // ========= 数据注入 =========
    var TOOLS_DATA = @@TOOLS_JSON@@;
    var CATS_DATA = @@CATEGORIES_JSON@@;
    var SCENES_DATA = @@SCENES_JSON@@;
    var PRICES_DATA = @@PRICES_JSON@@;

    // 给工具添加 id
    for (var i = 0; i < TOOLS_DATA.length; i++) TOOLS_DATA[i].id = i + 1;

    // ========= 状态管理 =========
    var S = {{
      category: 'all', keyword: '', price: 'all', rating: 'all', scene: 'all',
      favorites: safeLoad('favorites', []), likes: safeLoad('likes', {{}}),
      likedThisSession: {{}}, detailId: null, aiOpen: false, searchDebounce: null
    }};

    function safeLoad(key, def) {{
      try {{
        var v = localStorage.getItem(key);
        return v ? JSON.parse(v) : def;
      }} catch (e) {{ return def; }}
    }}
    function safeSave(key, val) {{
      try {{ localStorage.setItem(key, JSON.stringify(val)); }} catch (e) {{}}
    }}
    function esc(s) {{
      return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
    }}
    function priceBadge(price) {{
      var cls = price === 'free' ? 'price-free' : (price === 'free+paid' ? 'price-freepaid' : 'price-paid');
      var text = PRICES_DATA[price] ? PRICES_DATA[price].icon + ' ' + PRICES_DATA[price].name : price;
      return '<span class="price-badge ' + cls + '">' + esc(text) + '</span>';
    }}
    function formatNum(n) {{
      if (n >= 10000) return (n/10000).toFixed(1) + 'w';
      if (n >= 1000) return (n/1000).toFixed(1) + 'k';
      return String(n);
    }}
    function showToast(msg) {{
      var c = document.getElementById('toastContainer');
      if (!c) return;
      var el = document.createElement('div');
      el.className = 'toast';
      el.innerHTML = esc(msg);
      c.appendChild(el);
      setTimeout(function() {{ el.style.opacity = '0'; el.style.transform='translateY(-10px)'; el.style.transition='all .3s'; setTimeout(function() {{ el.remove(); }}, 300); }}, 2500);
    }}

    // ========= 过滤/排序 =========
    function filterTools() {{
      var kw = S.keyword.trim().toLowerCase();
      var list = TOOLS_DATA.filter(function(t) {{
        if (S.category !== 'all' && t.category !== S.category) return false;
        if (S.price !== 'all' && t.price !== S.price) return false;
        if (S.rating !== 'all' && parseFloat(t.rating) < parseFloat(S.rating)) return false;
        if (S.scene !== 'all' && t.scenes.indexOf(S.scene) === -1) return false;
        if (kw) {{
          var hay = (t.name + ' ' + t.en + ' ' + t.desc + ' ' + t.tags.join(' ')).toLowerCase();
          if (hay.indexOf(kw) === -1) return false;
        }}
        return true;
      }});
      list.sort(function(a, b) {{ return b.likes - a.likes; }});
      return list;
    }}

    // ========= 渲染工具卡片 =========
    function renderToolGrid() {{
      var list = filterTools();
      var grid = document.getElementById('toolGrid');
      var tc = document.getElementById('toolCount');
      if (tc) tc.innerHTML = '共 <strong>' + list.length + '</strong> 个工具';
      if (!grid) return;
      if (list.length === 0) {{
        grid.innerHTML = '<div style="padding:60px 20px;text-align:center;color:#9ba0b8"><div style="font-size:48px;margin-bottom:16px">🔍</div><div style="font-size:16px">没有找到匹配的工具</div><div style="font-size:13px;margin-top:8px;opacity:.7">试试其他关键词或调整筛选条件</div></div>';
        return;
      }}
      var html = '';
      for (var i = 0; i < list.length; i++) {{
        var t = list[i];
        var isFav = S.favorites.indexOf(t.id) !== -1;
        html += '<article class="tool-card" data-action="tool-detail" data-id="' + t.id + '" tabindex="0" role="button" aria-label="' + esc(t.name) + '">' +
                '<div class="tool-header">' +
                '<div class="tool-icon" aria-hidden="true">' + t.icon + '</div>' +
                '<div style="flex:1;min-width:0">' +
                '<div class="tool-title">' + esc(t.name) + '</div>' +
                '<div class="tool-en">' + esc(t.en) + '</div>' +
                '</div>' +
                '</div>' +
                '<div class="tool-desc">' + esc(t.desc) + '</div>' +
                '<div class="tool-tags">';
        var maxTags = Math.min(t.tags.length, 3);
        for (var j = 0; j < maxTags; j++) {{
          html += '<span class="tool-tag">' + esc(t.tags[j]) + '</span>';
        }}
        html += '</div>' +
                '<div class="tool-meta">' +
                '<div>' + priceBadge(t.price) + '</div>' +
                '<div class="tool-rating">⭐ ' + t.rating.toFixed(1) + '</div>' +
                '<div class="tool-likes">👍 ' + formatNum(t.likes) + '</div>' +
                '</div>' +
                '</article>';
      }}
      grid.innerHTML = html;
    }}

    // ========= 渲染 Dashboard =========
    function renderDashboard() {{
      var el = document.getElementById('dashBoard');
      if (!el) return;
      var keys = Object.keys(CATS_DATA);
      var html = '';
      for (var i = 0; i < keys.length; i++) {{
        var c = CATS_DATA[keys[i]];
        var count = TOOLS_DATA.filter(function(t) {{ return t.category === keys[i]; }}).length;
        html += '<div class="dash-card" data-action="category-select" data-category="' + keys[i] + '" tabindex="0" role="button" aria-label="' + esc(c.name) + '(' + count + '个工具)">' +
                '<div class="dash-icon">' + c.icon + '</div>' +
                '<div class="dash-name">' + esc(c.name) + '</div>' +
                '<div class="dash-desc">' + esc(c.desc) + '</div>' +
                '<div class="dash-count"><span class="dash-count-num">' + count + ' 个工具</span><span class="dash-count-label">→</span></div>' +
                '</div>';
      }}
      el.innerHTML = html;
    }}

    // ========= 渲染分类 Tabs =========
    function renderCategoryTabs() {{
      var el = document.getElementById('categoryTabs');
      if (!el) return;
      var html = '<button type="button" class="category-tab" data-action="category-select" data-category="all" aria-pressed="' + (S.category === 'all') + '">✨ 全部工具</button>';
      var keys = Object.keys(CATS_DATA);
      for (var i = 0; i < keys.length; i++) {{
        var c = CATS_DATA[keys[i]];
        html += '<button type="button" class="category-tab" data-action="category-select" data-category="' + keys[i] + '" aria-pressed="' + (S.category === keys[i]) + '">' + c.icon + ' ' + esc(c.name) + '</button>';
      }}
      el.innerHTML = html;
    }}

    // ========= 渲染排行榜 =========
    function renderLeaderboard(targetId, n) {{
      var el = document.getElementById(targetId);
      if (!el) return;
      var sorted = TOOLS_DATA.slice().sort(function(a, b) {{ return b.likes - a.likes; }});
      if (n) sorted = sorted.slice(0, n);
      var html = '';
      for (var i = 0; i < sorted.length; i++) {{
        var t = sorted[i];
        html += '<div class="leader-row" data-action="tool-detail" data-id="' + t.id + '" tabindex="0" role="button" aria-label="' + esc(t.name) + '">' +
                '<div class="leader-rank">' + (i + 1) + '</div>' +
                '<div class="leader-info"><span class="leader-icon">' + t.icon + '</span><span class="leader-name">' + esc(t.name) + '</span> <span style="font-size:12px;color:#5e6275">⭐ ' + t.rating.toFixed(1) + '</span></div>' +
                '<div class="leader-likes">👍 ' + formatNum(t.likes) + '</div>' +
                '</div>';
      }}
      el.innerHTML = html;
    }}

    // ========= 渲染场景推荐 =========
    function renderSceneContainer() {{
      var el = document.getElementById('sceneContainer');
      if (!el) return;
      var sceneTools = {{
        beginner: {{ icon: '🎯', title: '新手入门', desc: '最适合新手的基础工具，零门槛体验AI', ids: [1, 2, 3, 6, 40] }},
        enterprise: {{ icon: '🏢', title: '企业办公', desc: '提升企业办公效率的专业AI工具', ids: [45, 1, 2, 36, 60] }},
        creator: {{ icon: '🎨', title: '内容创作者', desc: '创作绘画、视频、文案的最佳AI工具', ids: [11, 13, 15, 17, 33, 40] }},
        developer: {{ icon: '💻', title: '开发者工具', desc: '编码辅助、智能代理、开源框架', ids: [23, 24, 25, 26, 28, 29] }},
        chinese: {{ icon: '🀄', title: '中文友好', desc: '中文理解优秀的国产大模型和工具', ids: [3, 6, 5, 71, 70] }},
        opensource: {{ icon: '📦', title: '开源免费', desc: '开源项目和可本地部署的工具', ids: [13, 26, 9, 29, 50] }}
      }};
      var html = '';
      var sceneKeys = Object.keys(sceneTools);
      for (var i = 0; i < sceneKeys.length; i++) {{
        var s = sceneTools[sceneKeys[i]];
        var toolsList = s.ids.map(function(id) {{ var f = TOOLS_DATA.filter(function(x) {{ return x.id === id; }}); return f.length ? f[0] : null; }}).filter(function(x) {{ return x; }});
        var names = toolsList.slice(0, 4).map(function(t) {{ return t.icon + ' ' + t.name; }}).join(' · ');
        html += '<div class="scene-card" data-action="filter-scene" data-value="' + sceneKeys[i] + '" tabindex="0" role="button" aria-label="' + esc(s.title) + '">' +
                '<div class="scene-icon">' + s.icon + '</div>' +
                '<div class="scene-name">' + esc(s.title) + '</div>' +
                '<div class="scene-desc">' + esc(s.desc) + '</div>' +
                '<div style="font-size:11px;color:#a78bfa;padding-top:10px;border-top:1px solid rgba(124,77,255,.2);margin-top:8px">' + esc(names) + '</div>' +
                '</div>';
      }}
      el.innerHTML = html;
    }}

    // ========= 渲染 FAQ =========
    function renderFAQ() {{
      var el = document.getElementById('faqContainer');
      if (!el) return;
      var faqs = [
        {{ q: '这些AI工具需要付费吗？', a: '大多数工具提供免费版本或免费试用。文本生成类工具（如ChatGPT、Kimi）基础功能免费，高级功能需订阅。专业绘画工具（如Midjourney）和部分企业服务需付费。' }},
        {{ q: '中文友好的工具有哪些？', a: '推荐国产大模型：Kimi（月之暗面）、通义千问（阿里）、豆包（字节）、文心一言（百度）、DeepSeek深度求索。这些工具对中文理解优秀，且无需科学上网即可使用。' }},
        {{ q: '如何选择适合我的AI绘画工具？', a: '新手入门：Midjourney（质量最高）、Ideogram（文字准确）；追求免费/开源：Stable Diffusion、Flux、Leonardo.Ai；需要生成文字的设计：Ideogram；追求速度+质量：Flux。' }},
        {{ q: '我是程序员，有哪些推荐？', a: 'Cursor（顶级AI编程IDE）、GitHub Copilot（VSCode首选）、Windsurf（Agent功能强）、Claude 3.5 Sonnet（代码助手）。另外可了解开源Agent框架：LangGraph、CrewAI、AutoGPT。' }},
        {{ q: '数据隐私和安全如何保障？', a: '隐私敏感场景推荐：使用本地部署的开源模型（Llama 3、Qwen、Stable Diffusion）、使用支持Private Cloud的企业版、避免在公共工具中输入公司机密数据。' }},
        {{ q: '如何组合多个工具提升效率？', a: '常见组合方案：①内容创作：ChatGPT写文案 → Ideogram配图 → Runway做视频 → ElevenLabs配音 → Canva排版；②编程：Cursor写代码 → Copilot辅助 → Claude 3.5审查代码；③研究：Perplexity搜索 → Elicit论文分析。' }}
      ];
      var html = '';
      for (var i = 0; i < faqs.length; i++) {{
        html += '<div class="faq-item" data-action="faq-toggle" tabindex="0" aria-expanded="false" aria-label="' + esc(faqs[i].q) + '">' +
                '<div class="faq-question"><span>' + esc(faqs[i].q) + '</span><span class="faq-toggle" aria-hidden="true">+</span></div>' +
                '<div class="faq-answer"><p>' + esc(faqs[i].a) + '</p></div>' +
                '</div>';
      }}
      el.innerHTML = html;
    }}

    // ========= 渲染工具详情 =========
    function renderDetail(id) {{
      var t = null;
      for (var i = 0; i < TOOLS_DATA.length; i++) {{ if (TOOLS_DATA[i].id === id) {{ t = TOOLS_DATA[i]; break; }} }}
      var el = document.getElementById('detailContent');
      if (!t || !el) return;
      var isFav = S.favorites.indexOf(t.id) !== -1;
      var altTools = [];
      for (var j = 0; j < (t.alts || []).length; j++) {{
        for (var k = 0; k < TOOLS_DATA.length; k++) {{
          if (TOOLS_DATA[k].id === t.alts[j]) {{ altTools.push(TOOLS_DATA[k]); break; }}
        }}
      }}
      var html = '<div class="detail-hero" style="background:rgba(22,22,42,.7);border:1px solid rgba(124,77,255,.2);border-radius:20px;padding:40px;margin-bottom:24px;position:relative;overflow:hidden"><div class="detail-hero-top" style="display:flex;gap:24px;align-items:flex-start;margin-bottom:20px"><div class="detail-icon-lg" style="width:88px;height:88px;border-radius:24px;background:linear-gradient(135deg,rgba(167,139,250,.2),rgba(96,165,250,.15));display:flex;align-items:center;justify-content:center;font-size:48px;border:1px solid rgba(124,77,255,.3);flex-shrink:0">' + t.icon + '</div><div style="flex:1;min-width:0"><div style="font-size:36px;font-weight:800;letter-spacing:-.5px;margin-bottom:8px;color:#e8eaf6">' + esc(t.name) + '</div><div style="font-size:14px;color:#9ba0b8;margin-bottom:14px">' + esc(t.en) + ' ' + priceBadge(t.price) + ' <span style="margin-left:8px;color:#fbbf24">⭐ ' + t.rating.toFixed(1) + '</span> <span style="margin-left:8px">👍 ' + formatNum(t.likes) + '</span></div><div style="font-size:15px;line-height:1.8;color:#d8dce8">' + esc(t.desc) + '</div>';
      html += '<div style="margin:16px 0;display:flex;flex-wrap:wrap;gap:8px">';
      for (var jj = 0; jj < t.tags.length; jj++) {{ html += '<span style="padding:4px 10px;background:rgba(96,165,250,.12);border:1px solid rgba(96,165,250,.2);border-radius:8px;font-size:12px;color:#6ee7b7">' + esc(t.tags[jj]) + '</span>'; }}
      html += '</div><div class="detail-actions" style="display:flex;gap:12px;margin-top:24px;flex-wrap:wrap"><button type="button" class="detail-btn-primary" data-action="tool-external" data-id="' + t.id + '" style="background:linear-gradient(135deg,#a78bfa,#60a5fa);color:#fff;border:none;padding:14px 28px;border-radius:14px;font-weight:600;cursor:pointer;box-shadow:0 8px 24px rgba(167,139,250,.4);font-size:14px">🚀 立即体验</button><button type="button" class="detail-btn-secondary" data-action="tool-fav" data-id="' + t.id + '" style="background:rgba(251,191,36,.1);border:1px solid rgba(251,191,36,.3);color:#fbbf24;padding:14px 24px;border-radius:14px;font-weight:600;cursor:pointer;font-size:14px">' + (isFav ? '⭐ 已收藏' : '☆ 收藏工具') + '</button><button type="button" class="detail-btn-secondary" data-action="tool-like" data-id="' + t.id + '" style="background:rgba(248,113,113,.1);border:1px solid rgba(248,113,113,.3);color:#fca5a5;padding:14px 24px;border-radius:14px;font-weight:600;cursor:pointer;font-size:14px">👍 推荐</button><button type="button" class="detail-btn-secondary" data-action="tool-copy" data-id="' + t.id + '" style="background:rgba(96,165,250,.1);border:1px solid rgba(96,165,250,.3);color:#60a5fa;padding:14px 24px;border-radius:14px;font-weight:600;cursor:pointer;font-size:14px">🔗 复制链接</button></div></div></div></div>';
      html += '<div class="detail-grid" style="display:grid;grid-template-columns:1.5fr 1fr;gap:20px;margin-bottom:24px">';
      html += '<div style="background:rgba(22,22,42,.7);border:1px solid rgba(124,77,255,.2);border-radius:20px;padding:28px"><div style="font-size:20px;font-weight:700;margin-bottom:20px;padding-bottom:16px;border-bottom:1px solid rgba(124,77,255,.2);color:#e8eaf6">✨ 核心功能</div><div style="display:flex;flex-direction:column;gap:14px">';
      for (var k2 = 0; k2 < t.features.length; k2++) {{
        html += '<div style="display:flex;gap:14px;padding:14px;background:rgba(96,165,250,.06);border:1px solid rgba(96,165,250,.15);border-radius:12px"><div style="color:#6ee7b7;font-size:18px;font-weight:700;flex-shrink:0">✓</div><div style="font-size:14px;color:#d8dce8;line-height:1.7">' + esc(t.features[k2]) + '</div></div>';
      }}
      html += '</div></div>';
      html += '<div style="display:flex;flex-direction:column;gap:20px"><div style="background:rgba(22,22,42,.7);border:1px solid rgba(124,77,255,.2);border-radius:20px;padding:28px"><div style="font-size:20px;font-weight:700;margin-bottom:20px;padding-bottom:16px;border-bottom:1px solid rgba(124,77,255,.2);color:#e8eaf6">💡 优势与不足</div>';
      html += '<div style="background:rgba(110,231,183,.1);border:1px solid rgba(110,231,183,.25);border-radius:12px;padding:14px;font-size:13px;line-height:1.7;color:#a7f3d0;margin-bottom:10px"><strong>✓ 优势：</strong> ' + esc(t.pros) + '</div>';
      html += '<div style="background:rgba(248,113,113,.08);border:1px solid rgba(248,113,113,.2);border-radius:12px;padding:14px;font-size:13px;line-height:1.7;color:#fca5a5"><strong>⚠ 不足：</strong> ' + esc(t.cons) + '</div></div>';
      html += '<div style="background:rgba(22,22,42,.7);border:1px solid rgba(124,77,255,.2);border-radius:20px;padding:28px"><div style="font-size:20px;font-weight:700;margin-bottom:20px;padding-bottom:16px;border-bottom:1px solid rgba(124,77,255,.2);color:#e8eaf6">💰 价格详情</div>';
      html += '<div style="background:rgba(96,165,250,.06);border:1px solid rgba(96,165,250,.15);border-radius:12px;padding:16px;font-size:13px;line-height:1.8;color:#d8dce8;white-space:pre-line">' + esc(t.price_info) + '</div>';
      html += '<a href="' + esc(t.url) + '" target="_blank" rel="noopener" style="display:block;margin-top:16px;padding:14px;background:rgba(167,139,250,.1);border:1px solid rgba(167,139,250,.3);border-radius:12px;color:#a78bfa;font-size:13px;text-decoration:none;word-break:break-all;transition:all .25s">🔗 ' + esc(t.url) + '</a></div></div></div>';
      if (altTools.length) {{
        html += '<div style="background:rgba(22,22,42,.7);border:1px solid rgba(124,77,255,.2);border-radius:20px;padding:28px;margin-bottom:24px"><div style="font-size:20px;font-weight:700;margin-bottom:20px;padding-bottom:16px;border-bottom:1px solid rgba(124,77,255,.2);color:#e8eaf6">🔄 相关工具推荐</div><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px">';
        for (var m = 0; m < altTools.length; m++) {{
          var alt = altTools[m];
          html += '<div class="alt-tool-card" data-action="tool-detail" data-id="' + alt.id + '" tabindex="0" role="button" style="padding:16px;background:rgba(96,165,250,.04);border:1px solid rgba(96,165,250,.15);border-radius:14px;cursor:pointer;transition:all .25s;display:flex;gap:12px;align-items:center"><span style="font-size:22px">' + alt.icon + '</span><div style="flex:1;min-width:0"><div style="font-size:14px;font-weight:600;color:#d8dce8;margin-bottom:4px">' + esc(alt.name) + '</div><span style="font-size:11px;color:#9ba0b8">⭐ ' + alt.rating.toFixed(1) + '</span></div></div>';
        }}
        html += '</div></div>';
      }}
      el.innerHTML = html;
    }}

    // ========= 页面切换 =========
    function showPage(page) {{
      var pages = ['homePage', 'favoritesPage', 'leaderboardPage', 'detailPage'];
      var pgEl = null;
      for (var i = 0; i < pages.length; i++) {{
        pgEl = document.getElementById(pages[i]);
        if (pgEl) pgEl.style.display = (page === pages[i]) ? 'block' : 'none';
      }}
      window.scrollTo(0, 0);
    }}

    // ========= 收藏列表 =========
    function renderFavorites() {{
      var el = document.getElementById('favoritesContent');
      if (!el) return;
      var list = [];
      for (var i = 0; i < TOOLS_DATA.length; i++) {{
        if (S.favorites.indexOf(TOOLS_DATA[i].id) !== -1) list.push(TOOLS_DATA[i]);
      }}
      if (list.length === 0) {{
        el.innerHTML = '<div style="padding:80px 20px;text-align:center;color:#9ba0b8"><div style="font-size:64px;margin-bottom:20px">⭐</div><div style="font-size:18px;margin-bottom:10px">还没有收藏工具</div><div style="font-size:13px;opacity:.7">浏览工具卡片，点击收藏喜欢的工具</div></div>';
        return;
      }}
      var html = '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;margin-top:20px">';
      for (var i2 = 0; i2 < list.length; i2++) {{
        var ft = list[i2];
        html += '<article class="tool-card" data-action="tool-detail" data-id="' + ft.id + '" tabindex="0" role="button" aria-label="' + esc(ft.name) + '" style="padding:24px;background:rgba(22,22,42,.7);border:1px solid rgba(124,77,255,.2);border-radius:20px;cursor:pointer;transition:all .28s cubic-bezier(.4,0,.2,1)"><div class="tool-header" style="display:flex;align-items:flex-start;gap:14px;margin-bottom:14px"><div class="tool-icon" style="width:52px;height:52px;border-radius:14px;background:linear-gradient(135deg,rgba(167,139,250,.15),rgba(96,165,250,.12));display:flex;align-items:center;justify-content:center;font-size:26px;transition:all .3s;flex-shrink:0;border:1px solid rgba(124,77,255,.3)">' + ft.icon + '</div><div style="flex:1;min-width:0"><div class="tool-title" style="font-size:17px;font-weight:600;margin-bottom:2px;color:#e8eaf6">' + esc(ft.name) + '</div><div class="tool-en" style="font-size:12px;color:#5e6275">' + esc(ft.en) + '</div></div></div><div class="tool-desc" style="font-size:13px;color:#9ba0b8;line-height:1.65;margin-bottom:14px">' + esc(ft.desc) + '</div><div class="tool-meta" style="display:flex;align-items:center;justify-content:space-between;padding-top:14px;border-top:1px solid rgba(124,77,255,.2);font-size:12px;color:#9ba0b8"><div>' + priceBadge(ft.price) + '</div><div class="tool-rating" style="color:#fbbf24;font-weight:500">⭐ ' + ft.rating.toFixed(1) + '</div><div class="tool-likes" style="color:#f87171">👍 ' + formatNum(ft.likes) + '</div></div></article>';
      }}
      html += '</div>';
      el.innerHTML = html;
    }}

    // ========= AI 助手 =========
    function renderQuickQuestions() {{
      var el = document.getElementById('aiQuickQuestions');
      if (!el) return;
      var qs = ['推荐免费的AI绘画工具', '有哪些适合中文用户的工具？', '程序员用哪些AI工具？', '视频生成有哪些推荐？', '企业办公场景推荐'];
      var html = '';
      for (var i = 0; i < qs.length; i++) {{
        html += '<button type="button" class="ai-quick" data-action="ai-quick" data-q="' + esc(qs[i]) + '" style="padding:6px 12px;background:rgba(96,165,250,.1);border:1px solid rgba(96,165,250,.2);border-radius:10px;color:#60a5fa;font-size:12px;cursor:pointer;transition:all .25s;margin:4px">' + esc(qs[i]) + '</button>';
      }}
      el.innerHTML = html;
    }}
    function aiAddMessage(text, isUser) {{
      var el = document.getElementById('aiMessages');
      if (!el) return;
      var msg = document.createElement('div');
      msg.className = 'ai-msg ' + (isUser ? 'user' : 'assistant');
      msg.style.cssText = 'padding:12px 16px;background:' + (isUser ? 'rgba(167,139,250,.15);margin-left:40px;border:1px solid rgba(167,139,250,.3)' : 'rgba(22,22,42,.9);margin-right:40px;border:1px solid rgba(124,77,255,.2)') + ';border-radius:14px;font-size:13px;line-height:1.7;color:#e8eaf6;white-space:pre-line';
      msg.textContent = text;
      el.appendChild(msg);
      el.scrollTop = el.scrollHeight;
    }}
    function aiAnswer(q) {{
      var lower = q.toLowerCase();
      var matched = [];
      if (lower.indexOf('绘画') !== -1 || lower.indexOf('图像') !== -1 || lower.indexOf('画图') !== -1 || lower.indexOf('image') !== -1) {{
        for (var i = 0; i < TOOLS_DATA.length; i++) {{ if (TOOLS_DATA[i].category === 'image') matched.push(TOOLS_DATA[i]); }}
      }} else if (lower.indexOf('编程') !== -1 || lower.indexOf('代码') !== -1 || lower.indexOf('程序员') !== -1 || lower.indexOf('开发') !== -1) {{
        for (var i2 = 0; i2 < TOOLS_DATA.length; i2++) {{ if (TOOLS_DATA[i2].category === 'code') matched.push(TOOLS_DATA[i2]); }}
      }} else if (lower.indexOf('视频') !== -1) {{
        for (var i3 = 0; i3 < TOOLS_DATA.length; i3++) {{ if (TOOLS_DATA[i3].category === 'video') matched.push(TOOLS_DATA[i3]); }}
      }} else if (lower.indexOf('语音') !== -1 || lower.indexOf('音乐') !== -1 || lower.indexOf('配音') !== -1) {{
        for (var i4 = 0; i4 < TOOLS_DATA.length; i4++) {{ if (TOOLS_DATA[i4].category === 'audio') matched.push(TOOLS_DATA[i4]); }}
      }} else if (lower.indexOf('办公') !== -1 || lower.indexOf('文档') !== -1) {{
        for (var i5 = 0; i5 < TOOLS_DATA.length; i5++) {{ if (TOOLS_DATA[i5].category === 'productivity') matched.push(TOOLS_DATA[i5]); }}
      }} else if (lower.indexOf('免费') !== -1 || lower.indexOf('free') !== -1) {{
        for (var i6 = 0; i6 < TOOLS_DATA.length; i6++) {{ if (TOOLS_DATA[i6].price === 'free') matched.push(TOOLS_DATA[i6]); }}
      }} else if (lower.indexOf('中文') !== -1 || lower.indexOf('国产') !== -1) {{
        for (var i7 = 0; i7 < TOOLS_DATA.length; i7++) {{ if (TOOLS_DATA[i7].scenes.indexOf('chinese') !== -1) matched.push(TOOLS_DATA[i7]); }}
      }} else if (lower.indexOf('agent') !== -1 || lower.indexOf('智能代理') !== -1) {{
        for (var i8 = 0; i8 < TOOLS_DATA.length; i8++) {{ if (TOOLS_DATA[i8].category === 'agent') matched.push(TOOLS_DATA[i8]); }}
      }} else {{
        for (var i9 = 0; i9 < Math.min(5, TOOLS_DATA.length); i9++) matched.push(TOOLS_DATA[i9]);
      }}
      matched.sort(function(a, b) {{ return b.likes - a.likes; }});
      var top = matched.slice(0, 4);
      var answer = '根据你的需求，推荐以下工具:\\n\\n';
      for (var t = 0; t < top.length; t++) {{
        answer += (t + 1) + '. ' + top[t].icon + ' ' + top[t].name + '\\n';
        answer += '   ' + top[t].desc + '\\n';
        var pName = (PRICES_DATA[top[t].price] && PRICES_DATA[top[t].price].name) ? PRICES_DATA[top[t].price].name : '';
        answer += '   评分：⭐ ' + top[t].rating.toFixed(1) + ' | ' + pName + '\\n\\n';
      }}
      answer += '💡 提示：可以点击工具卡片查看详细信息和优缺点分析，再决定使用哪个工具。';
      return answer;
    }}

    // ========= 事件委托 =========
    document.addEventListener('click', function(e) {{
      var el = e.target.closest('[data-action]');
      if (!el) return;
      var action = el.getAttribute('data-action');
      var id = parseInt(el.getAttribute('data-id'), 10);
      switch (action) {{
        case 'nav-home':
          showPage('homePage'); break;
        case 'nav-favorites':
          renderFavorites(); showPage('favoritesPage'); break;
        case 'nav-leaderboard':
          renderLeaderboard('leaderboardContent'); showPage('leaderboardPage'); break;
        case 'tool-detail':
          S.detailId = id; renderDetail(id); showPage('detailPage'); break;
        case 'tool-fav':
          e.stopPropagation();
          var favIdx = S.favorites.indexOf(id);
          if (favIdx !== -1) {{ S.favorites.splice(favIdx, 1); showToast('已取消收藏'); }}
          else {{ S.favorites.push(id); showToast('已收藏到我的列表'); }}
          safeSave('favorites', S.favorites);
          if (S.detailId) renderDetail(S.detailId);
          if (document.getElementById('favoritesPage').style.display === 'block') renderFavorites();
          break;
        case 'tool-like':
          e.stopPropagation();
          if (S.likedThisSession[id]) {{ showToast('您已经推荐过啦'); return; }}
          S.likedThisSession[id] = true;
          for (var idx = 0; idx < TOOLS_DATA.length; idx++) {{
            if (TOOLS_DATA[idx].id === id) {{ TOOLS_DATA[idx].likes += 1; break; }}
          }}
          safeSave('likes', S.likes);
          showToast('感谢推荐！');
          if (S.detailId) renderDetail(S.detailId);
          renderToolGrid();
          break;
        case 'tool-external':
          for (var idx2 = 0; idx2 < TOOLS_DATA.length; idx2++) {{
            if (TOOLS_DATA[idx2].id === id) {{ window.open(TOOLS_DATA[idx2].url, '_blank'); break; }}
          }}
          break;
        case 'tool-copy':
          var copyTool = null;
          for (var idx3 = 0; idx3 < TOOLS_DATA.length; idx3++) {{
            if (TOOLS_DATA[idx3].id === id) {{ copyTool = TOOLS_DATA[idx3]; break; }}
          }}
          if (copyTool) {{
            var copyText = copyTool.name + ' - ' + copyTool.url;
            try {{
              var textarea = document.createElement('textarea');
              textarea.value = copyText;
              document.body.appendChild(textarea);
              textarea.select();
              document.execCommand('copy');
              document.body.removeChild(textarea);
              showToast('已复制链接');
            }} catch(e2) {{ showToast('复制失败'); }}
          }}
          break;
        case 'category-select':
          S.category = el.getAttribute('data-category');
          renderCategoryTabs(); renderToolGrid(); break;
        case 'filter-price':
          S.price = el.getAttribute('data-value');
          var priceBtns = document.querySelectorAll('[data-action="filter-price"]');
          for (var pb = 0; pb < priceBtns.length; pb++) {{ priceBtns[pb].classList.toggle('active', priceBtns[pb].getAttribute('data-value') === S.price); }}
          renderToolGrid(); break;
        case 'filter-rating':
          S.rating = el.getAttribute('data-value');
          var ratingBtns = document.querySelectorAll('[data-action="filter-rating"]');
          for (var rb = 0; rb < ratingBtns.length; rb++) {{ ratingBtns[rb].classList.toggle('active', ratingBtns[rb].getAttribute('data-value') === S.rating); }}
          renderToolGrid(); break;
        case 'filter-scene':
          S.scene = el.getAttribute('data-value');
          var sceneBtns = document.querySelectorAll('[data-action="filter-scene"]');
          for (var sb = 0; sb < sceneBtns.length; sb++) {{ sceneBtns[sb].classList.toggle('active', sceneBtns[sb].getAttribute('data-value') === S.scene); }}
          renderToolGrid(); break;
        case 'hero-search':
          var searchInp = document.getElementById('heroSearch');
          if (searchInp) {{ S.keyword = searchInp.value; renderToolGrid(); }}
          break;
        case 'faq-toggle':
          var expanded = el.getAttribute('aria-expanded') === 'true';
          el.setAttribute('aria-expanded', String(!expanded)); break;
        case 'ai-toggle':
          S.aiOpen = !S.aiOpen;
          var aipanel = document.getElementById('aiPanel');
          var aibtn = document.getElementById('aiToggleBtn');
          if (aipanel) aipanel.style.display = S.aiOpen ? 'flex' : 'none';
          if (aibtn) aibtn.style.display = S.aiOpen ? 'none' : 'flex';
          if (S.aiOpen) {{
            var msgsEl = document.getElementById('aiMessages');
            if (msgsEl && msgsEl.children.length === 0) {{
              aiAddMessage('你好！我是AI工具导航助手 👋\\n\\n我可以帮你推荐适合的工具。你可以直接问我，也可以点击下方快捷问题。\\n\\n例如：免费的AI绘画工具、程序员常用工具等。', false);
            }}
          }}
          break;
        case 'ai-quick':
          var q1 = el.getAttribute('data-q');
          aiAddMessage(q1, true);
          setTimeout(function() {{ aiAddMessage(aiAnswer(q1), false); }}, 400);
          break;
        case 'ai-send':
          var inpEl = document.getElementById('aiInput');
          if (inpEl && inpEl.value.trim()) {{
            var q2 = inpEl.value.trim();
            aiAddMessage(q2, true);
            inpEl.value = '';
            setTimeout(function() {{ aiAddMessage(aiAnswer(q2), false); }}, 400);
          }}
          break;
      }}
    }});

    // ========= 搜索输入 =========
    document.addEventListener('input', function(e) {{
      if (e.target.id === 'heroSearch' || e.target.id === 'topSearch') {{
        clearTimeout(S.searchDebounce);
        var val = e.target.value;
        if (e.target.id === 'topSearch' && val !== S.keyword) {{
          showPage('homePage');
          var otherInp = document.getElementById('heroSearch');
          if (otherInp && otherInp.value !== val) otherInp.value = val;
        }}
        S.searchDebounce = setTimeout(function() {{
          S.keyword = val;
          renderToolGrid();
        }}, 280);
      }}
    }});

    document.addEventListener('keydown', function(e) {{
      if (e.key === 'Enter' && (e.target.id === 'heroSearch' || e.target.id === 'topSearch')) {{
        e.preventDefault();
        S.keyword = e.target.value; renderToolGrid();
      }} else if (e.key === 'Enter' && e.target.id === 'aiInput') {{
        var sendBtn = document.querySelector('[data-action="ai-send"]');
        if (sendBtn) sendBtn.click();
      }} else if (e.key === 'Enter' && e.target.hasAttribute && e.target.hasAttribute('data-action')) {{
        e.target.click();
      }}
    }});

    // ========= 滚动 =========
    var ticking = false;
    window.addEventListener('scroll', function() {{
      if (!ticking) {{
        window.requestAnimationFrame(function() {{
          var backBtn = document.getElementById('backToTop');
          if (backBtn) backBtn.style.display = window.scrollY > 300 ? 'flex' : 'none';
          ticking = false;
        }});
        ticking = true;
      }}
    }}, {{ passive: true }});

    document.getElementById('backToTop').addEventListener('click', function() {{
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }});

    // ========= 初始化 =========
    renderDashboard();
    renderCategoryTabs();
    renderToolGrid();
    renderLeaderboard('topLeaderboard', 15);
    renderSceneContainer();
    renderFAQ();
    renderQuickQuestions();
    var totalCount = document.getElementById('statTotal');
    if (totalCount) totalCount.textContent = TOOLS_DATA.length;
    document.getElementById('aiToggleBtn').style.display = 'flex';

  })();
  </script>
</body>
</html>
'''

# 计算用于替换的变量
categories_len = str(len(CATEGORIES))
free_count = str(sum(1 for t in tools if t["price"] in ("free", "free+paid")))

# 在 body_html 中替换占位符
body_html_final = body_html.replace('@@TOTAL@@', str(total))
body_html_final = body_html_final.replace('@@CATEGORIES_LEN@@', categories_len)
body_html_final = body_html_final.replace('@@FREE_COUNT@@', free_count)
body_html_final = body_html_final.replace('@@TOOLS_JSON@@', tools_json)
body_html_final = body_html_final.replace('@@CATEGORIES_JSON@@', categories_json)
body_html_final = body_html_final.replace('@@SCENES_JSON@@', scenes_json)
body_html_final = body_html_final.replace('@@PRICES_JSON@@', prices_json)

# 关键：将 Python f-string 转义的 {{ 和 }} 还原为 JavaScript 原生的 { 和 }
body_html_final = body_html_final.replace('{{', '{').replace('}}', '}')

# 生成完整的 HTML 文件
html_content = '<!DOCTYPE html>\n'
html_content += '<html lang="zh-CN">\n'
html_content += '<head>\n'
html_content += '  <meta charset="UTF-8">\n'
html_content += '  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
html_content += '  <title>AI工具导航 · 精选全球优秀AI工具 | AI Tool Navigator</title>\n'
html_content += '  <meta name="description" content="一站式发现全球优秀的人工智能工具，涵盖文本生成、图像创作、视频制作、编程辅助、智能代理等15大领域。' + str(total) + '+精选工具，真实评测，精准匹配。">\n'
html_content += '  <meta name="keywords" content="AI工具导航,AI工具,人工智能,ChatGPT,Midjourney,AI写作,AI绘画,AI视频,AI编程,Agent,大模型">\n'
html_content += '  <link rel="icon" href="data:image/svg+xml,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 100 100\'><text y=\'.9em\' font-size=\'90\'>✨</text></svg>">\n'
html_content += '  <style>\n' + css + '\n  </style>\n'
html_content += '</head>\n'
html_content += '<body>\n'
html_content += body_html_final

# 写入文件
output_path = r'd:\小周\创业文件夹\自动化工作流\02_网站制作自动化\网站10-AI工具导航\index.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

print('已生成 index.html，共 ' + str(total) + ' 个工具')
print('文件位置：' + output_path)
print('文件大小：' + str(len(html_content)) + ' 字符')