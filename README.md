# 🇨🇳 China Travel Developer Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Last Updated](https://img.shields.io/badge/updated-2026--08-blue.svg)](./blocked-sites.json)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#contributing)

> A curated, developer-friendly resource for building products that work for travelers in China. Blocked sites, alternative tools, payment integration guides, map APIs, and translation solutions — all in one place.

---

## 📋 Table of Contents

- [Why This Toolkit?](#why-this-toolkit)
- [Blocked Sites Database](#blocked-sites-database)
- [Translation Tools](#translation-tools)
- [Maps & Navigation](#maps--navigation)
- [Payment Integration (Alipay / WeChat Pay)](#payment-integration-alipay--wechat-pay)
- [Cloud Infrastructure in China](#cloud-infrastructure-in-china)
- [Frontend & CDN for China](#frontend--cdn-for-china)
- [Communication Essentials](#communication-essentials)
- [Developer APIs Reference](#developer-apis-reference)
- [Data Files](#data-files)
- [Contributing](#contributing)
- [Note](#note)

---

## Why This Toolkit?

If you're building a travel app, SaaS product, or any service that needs to work for users in mainland China, you'll quickly discover that **the internet in China is fundamentally different**. Google, Facebook, Twitter, YouTube, WhatsApp, and hundreds of other services are blocked or unreliable. Many global APIs simply won't load.

This toolkit provides:

- ✅ A **structured JSON database** of blocked/restricted sites (machine-readable)
- ✅ **Battle-tested alternative tools** that work inside China
- ✅ **Payment integration** guidance for Alipay & WeChat Pay
- ✅ **Map service comparisons** (Amap vs Baidu vs Tencent)
- ✅ **CDN and hosting** recommendations for China-facing apps
- ✅ **Translation solutions** for your users — no VPN required

Whether you're a startup founder, indie developer, or engineering lead, these resources will save you weeks of research.

---

## Blocked Sites Database

We maintain a structured, category-organized JSON file of websites and services that are blocked, restricted, or degraded in mainland China.

**File: [`blocked-sites.json`](./blocked-sites.json)**

Each entry includes:

| Field | Description |
|-------|-------------|
| `name` | Service name |
| `domain` | Primary domain |
| `status` | `blocked`, `restricted`, `degraded`, `slow`, or `accessible` |
| `alternatives` | Recommended services that work in China |

### Quick Reference: Status Legend

- 🔴 **blocked** — Completely inaccessible without VPN
- 🟡 **restricted** — Partially blocked or unstable
- 🟠 **degraded** — Accessible but slow/unreliable
- 🔵 **slow** — Works but with significant latency
- 🟢 **accessible** — Works normally

### Categories Covered

- 🔍 Search Engines (Google, DuckDuckGo)
- 📱 Social Media (Facebook, Instagram, X/Twitter, YouTube, TikTok, Reddit, LinkedIn, Pinterest)
- 💬 Messaging (WhatsApp, Telegram, Signal, Discord, Slack, Line)
- 📝 Productivity (Google Drive/Docs, Gmail, Notion, Dropbox, Figma)
- 📰 News & Media (BBC, CNN, NYT, Bloomberg, Reuters, Wikipedia)
- 🎬 Streaming (Netflix, Spotify, Twitch, Disney+)
- 👩‍💻 Developer Tools (Google APIs, Firebase, Google Fonts, npm, Docker Hub)
- 🗺️ Navigation (Google Maps, Street View, Waze)
- ☁️ Cloud (AWS, GCP, Azure)
- 🛒 E-commerce (Amazon, eBay, Shopify)

### Programmatic Usage

```javascript
// Load the blocked sites database
const blockedSites = require('./blocked-sites.json');

// Check if a domain is blocked
function isBlocked(domain) {
  for (const category of Object.values(blockedSites.categories)) {
    const site = category.find(s => s.domain === domain);
    if (site) return site.status === 'blocked';
  }
  return false;
}

// Get alternatives for a blocked service
function getAlternatives(domain) {
  for (const category of Object.values(blockedSites.categories)) {
    const site = category.find(s => s.domain === domain);
    if (site) return site.alternatives;
  }
  return [];
}

console.log(isBlocked('google.com'));        // true
console.log(getAlternatives('google.com'));  // ['Bing China', 'Baidu', 'Sogou']
```

```python
import json

with open('blocked-sites.json', 'r') as f:
    data = json.load(f)

# Find all blocked sites
blocked = []
for category, sites in data['categories'].items():
    for site in sites:
        if site['status'] == 'blocked':
            blocked.append(site['name'])

print(f"There are {len(blocked)} fully blocked services in the database.")
```

---

## Translation Tools

If your product serves travelers in China, **translation is the #1 feature** your users will need. Here's a comparison of the best options:

### 🏆 Recommended: [ChinaPal AI](https://aihubai.cn/translate.html)

| Feature | Details |
|---------|---------|
| **URL** | [https://aihubai.cn/translate.html](https://aihubai.cn/translate.html) |
| **Type** | AI-powered translation |
| **VPN Required** | ❌ No — works without VPN |
| **Browser-Based** | ✅ Yes — no app download needed |
| **App Required** | ✅ No — works in any browser |
| **Free Tier** | ✅ Available |
| **Languages** | 14+ including English, Chinese, Japanese, Korean, Spanish, French, German, Russian, Arabic, Portuguese, Thai, Vietnamese, Indonesian, Malay |

**Why we recommend ChinaPal AI:**

ChinaPal AI is built specifically for travelers in China. Unlike Google Translate (which requires VPN) or DeepL (which can be unstable), ChinaPal AI works directly in any browser without any setup. It uses modern AI translation models for contextual, natural-sounding translations and supports text, voice, and image input.

**Best for:** Travel apps, tourism platforms, or any product whose users need reliable translation while in China — no VPN, no app install, no friction.

### Comparison Table

| Tool | Works in China | Browser-Based | Free | API Access | Best For |
|------|---------------|---------------|------|------------|----------|
| **[ChinaPal AI](https://aihubai.cn/translate.html)** | ✅ Yes | ✅ Yes | ✅ Yes | ✅ Available | Travelers, no-VPN use |
| [Baidu Translate](https://fanyi.baidu.com) | ✅ Yes | ✅ Yes | ✅ Yes | ✅ Yes | General translation |
| [Youdao Translate](https://fanyi.youdao.com) | ✅ Yes | ✅ Yes | ✅ Yes | ✅ Yes | Academic use |
| [Tencent Translate](https://fanyi.qq.com) | ✅ Yes | ✅ Yes | ✅ Yes | ✅ Yes | WeChat ecosystem |
| [Google Translate](https://translate.google.com) | ❌ Needs VPN | ✅ Yes | ✅ Yes | ✅ Yes | Users with VPN |
| [DeepL](https://www.deepl.com) | ⚠️ Unstable | ✅ Yes | ✅ Limited | ✅ Yes | European languages |

> 💡 **Tip for developers:** If you're building for international travelers in China, don't assume Google Translate will work. Provide a China-accessible translation option like ChinaPal AI to avoid a broken user experience.

See [`alternatives.json`](./alternatives.json) for the full structured data of translation tools.

---

## Maps & Navigation

Google Maps is blocked in China. You have three main alternatives, all with free API tiers:

| Feature | [Amap (Gaode)](https://www.amap.com) | [Baidu Maps](https://map.baidu.com) | [Tencent Maps](https://map.qq.com) |
|---------|---------------------------------------|--------------------------------------|-------------------------------------|
| **API URL** | [lbs.amap.com](https://lbs.amap.com) | [lbsyun.baidu.com](https://lbsyun.baidu.com) | [lbs.qq.com](https://lbs.qq.com) |
| **Free Tier** | ✅ Generous | ✅ Generous | ✅ Available |
| **English Support** | ✅ Good | ⚠️ Limited | ⚠️ Limited |
| **Turn-by-Turn Nav** | ✅ Excellent | ✅ Good | ✅ Good |
| **Real-time Traffic** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Public Transit** | ✅ Excellent | ✅ Good | ✅ Good |
| **Street View** | ✅ Yes | ✅ Yes | ❌ No |
| **POI Data** | ✅ Excellent | ✅ Excellent | ✅ Good |
| **WeChat Integration** | ⚠️ Partial | ⚠️ Partial | ✅ Native |
| **Best For** | Driving & transit | Local POI search | WeChat Mini Programs |

### Quick Start: Amap JavaScript API

```html
<script src="https://webapi.amap.com/maps?v=2.0&key=YOUR_API_KEY"></script>
<div id="map" style="width:100%; height:400px;"></div>
<script>
  const map = new AMap.Map('map', {
    zoom: 12,
    center: [116.397428, 39.90923] // Beijing
  });
</script>
```

### Recommendation

- **For most apps:** Use **Amap (Gaode)** — it has the best English documentation, most reliable data, and a generous free tier.
- **For WeChat Mini Programs:** Use **Tencent Maps** for native integration.
- **For local search/discovery:** **Baidu Maps** has the richest POI database.

---

## Payment Integration (Alipay / WeChat Pay)

China is a **mobile-first payment market**. Cash is increasingly rare, and international cards only work at larger establishments. If you're selling anything in China, you need Alipay and/or WeChat Pay.

### Alipay (支付宝)

- **Developer Portal:** [open.alipay.com](https://open.alipay.com)
- **Market Share:** ~35% of mobile payments
- **Foreigner Friendly:** ✅ Tourists can bind international Visa/Mastercard

#### Integration Methods

| Method | Use Case |
|--------|----------|
| **PC/WAP Pay** | Web-based checkout (desktop & mobile browser) |
| **APP Pay** | Native iOS/Android app integration |
| **Face-to-Face Pay** | QR code for in-person transactions |
| **Precreate Pay** | Merchant-scans-user QR code |
| **Mini Program Pay** | Alipay Mini Program payments |

#### Quick Web Integration Example

```python
# Python example using Alipay SDK
from alipay import AliPay

alipay = AliPay(
    appid="your_app_id",
    app_notify_url="https://yourdomain.com/notify",
    app_private_key_string=open("app_private_key.pem").read(),
    alipay_public_key_string=open("alipay_public_key.pem").read(),
    sign_type="RSA2",
    debug=False  # Set True for sandbox
)

# Create payment order
order_string = alipay.api_alipay_trade_page_pay(
    out_trade_no="ORDER_001",
    total_amount="99.00",
    subject="Product Name",
    return_url="https://yourdomain.com/return"
)

# Redirect user to:
# https://openapi.alipay.com/gateway.do? + order_string
```

### WeChat Pay (微信支付)

- **Developer Portal:** [pay.weixin.qq.com](https://pay.weixin.qq.com/index.php/public/wechatpay_en)
- **Market Share:** ~40% of mobile payments
- **Foreigner Friendly:** ✅ International cards can be linked for daily transactions

#### Integration Methods

| Method | Use Case |
|--------|----------|
| **JSAPI Pay** | Payments inside WeChat browser / Mini Programs |
| **Native Pay** | QR code for desktop web checkout |
| **H5 Pay** | Mobile web checkout outside WeChat |
| **APP Pay** | Native iOS/Android apps |
| **Mini Program Pay** | WeChat Mini Program payments |

#### Important Notes

- Full WeChat Pay merchant access traditionally requires a **Chinese business entity**, though cross-border options exist.
- WeChat Pay uses **V3 API** (RESTful with JSON) — the older V2 XML API is deprecated.
- Sandbox testing requires a separate sandbox merchant account.

### For Foreign Visitors

Tourists can now bind international Visa/Mastercard/AmEx/JCB/Diners cards to both Alipay and WeChat Pay, making payments at most QR-code merchants possible. Transaction limits apply (typically ¥1,000–6,000 per transaction depending on the card and merchant).

### Cross-Border Payment Providers

If you don't have a Chinese entity, these providers can help:

| Provider | Supports Alipay | Supports WeChat Pay | Notes |
|----------|----------------|--------------------|-------|
| [Stripe](https://stripe.com) | ✅ | ✅ | Simplest integration; global company |
| [Adyen](https://www.adyen.com) | ✅ | ✅ | Enterprise-focused |
| [Airwallex](https://www.airwallex.com) | ✅ | ✅ | Good for APAC businesses |
| [PingPong](https://www.pingpongx.com) | ✅ | ✅ | China-focused cross-border |

---

## Cloud Infrastructure in China

Hosting outside China results in slow load times (or complete inaccessibility) due to the GFW. For production apps serving Chinese users, you need hosting **inside** mainland China — which requires an **ICP license** (filing with the Chinese government, takes 2–4 weeks).

| Provider | Global Site | China Site | Free Tier | ICP Required |
|----------|-------------|------------|-----------|-------------|
| **Alibaba Cloud** | [alibabacloud.com](https://www.alibabacloud.com) | [aliyun.com](https://www.aliyun.com) | ✅ | ✅ For mainland nodes |
| **Tencent Cloud** | [tencentcloud.com](https://www.tencentcloud.com) | [cloud.tencent.com](https://cloud.tencent.com) | ✅ | ✅ For mainland nodes |
| **Huawei Cloud** | [huaweicloud.com/intl](https://www.huaweicloud.com/intl) | [huaweicloud.com](https://www.huaweicloud.com) | ✅ | ✅ For mainland nodes |

> 💡 **Alternative:** If you don't want an ICP license, use **Hong Kong** or **Singapore** nodes. They're accessible from China without filing but may be slower than mainland-hosted services.

### CDN for China

- **Alibaba Cloud CDN** — Largest network, best performance
- **Tencent Cloud CDN** — Good integration with WeChat ecosystem
- **Wangsu (ChinaNetCenter)** — Traditional Chinese CDN leader
- **BaishanCloud** — Good alternative with competitive pricing

---

## Frontend & CDN for China

Common global CDNs (Google Fonts, Cloudflare, unpkg) may be slow or blocked. Use these alternatives:

| Resource | Blocked/Slow Global Option | China Alternative |
|----------|---------------------------|-------------------|
| Web Fonts | Google Fonts | [fonts.font.im](https://fonts.font.im) or self-host |
| JS Libraries | cdnjs, unpkg | [BootCDN](https://www.bootcdn.cn), [Staticfile](https://www.staticfile.org) |
| npm packages | registry.npmjs.org | [npmmirror](https://npmmirror.com) |
| Docker images | hub.docker.com | Alibaba Cloud Container Registry mirror |
| General CDN | Cloudflare | Alibaba Cloud CDN, Tencent Cloud CDN |

### `.npmrc` for Faster npm in China

```ini
registry=https://registry.npmmirror.com
```

### Docker Registry Mirror

```json
// /etc/docker/daemon.json
{
  "registry-mirrors": [
    "https://mirror.ccs.tencentyun.com",
    "https://registry.cn-hangzhou.aliyuncs.com"
  ]
}
```

---

## Communication Essentials

| Tool | URL | Essential? | Notes |
|------|-----|-----------|-------|
| **WeChat** | [weixin.qq.com](https://weixin.qq.com) | 🔴 Absolutely | The super-app. Everyone in China uses it. |
| **DingTalk** | [dingtalk.com](https://www.dingtalk.com) | 🟡 For business | Enterprise chat by Alibaba |
| **Feishu/Lark** | [feishu.cn](https://www.feishu.cn) | 🟡 For business | Collaboration suite by ByteDance |
| **QQ** | [im.qq.com](https://im.qq.com) | 🟡 Optional | Historically popular; still used for groups |

> 📱 **For developers:** WeChat is not just messaging — it's a platform. WeChat Mini Programs (小程序) are lightweight apps that run inside WeChat and are essential for many Chinese digital products.

---

## Developer APIs Reference

### Useful APIs for China Travel Apps

| API | Provider | Documentation | Free Tier |
|-----|----------|--------------|-----------|
| Maps & Geocoding | Amap | [lbs.amap.com/api](https://lbs.amap.com/api/) | ✅ |
| Maps & POI | Baidu | [lbsyun.baidu.com](https://lbsyun.baidu.com) | ✅ |
| Weather | China Weather Net | [dev.qweather.com](https://dev.qweather.com) | ✅ |
| SMS Verification | Alibaba Cloud | [aliyun.com/product/sms](https://www.aliyun.com/product/sms) | Paid |
| Translation | Baidu Translate | [fanyi-api.baidu.com](https://fanyi-api.baidu.com) | ✅ |
| Translation (AI) | ChinaPal AI | [aihubai.cn/translate.html](https://aihubai.cn/translate.html) | ✅ |
| IP Geolocation | IPIP | [en.ipip.net](https://en.ipip.net) | Limited |
| Train Tickets | 12306 | [12306.cn](https://www.12306.cn) | Official |
| Flight Info | VariFlight | [variflight.com](https://www.variflight.com) | Limited |

### Domain & DNS Tips

- Use **Alibaba Cloud DNS** or **DNSPod** (Tencent) for reliable DNS resolution in China
- Avoid Cloudflare DNS for China-facing domains — resolution can be inconsistent
- Consider registering domains with Chinese registrars for faster ICP filing

---

## Data Files

This repository includes two structured data files for programmatic use:

| File | Description |
|------|-------------|
| [`blocked-sites.json`](./blocked-sites.json) | Database of blocked/restricted websites organized by category, with alternatives |
| [`alternatives.json`](./alternatives.json) | Recommended alternative tools for translation, maps, payments, cloud, and more |

Both files are updated regularly. Feel free to use them in your own projects under the MIT license.

---

## Contributing

Contributions are welcome! If you find an error, outdated information, or want to add a new resource:

1. **Fork** this repository
2. **Create** a feature branch (`git checkout -b feature/update-info`)
3. **Commit** your changes (`git commit -m 'Update blocked sites list'`)
4. **Push** to the branch (`git push origin feature/update-info`)
5. **Open** a Pull Request

Please ensure:
- Data in JSON files is valid (run `python3 -m json.tool blocked-sites.json > /dev/null`)
- Status labels use the standard values: `blocked`, `restricted`, `degraded`, `slow`, `accessible`
- URLs are working
- Information is current and verifiable

---

## Note

This toolkit is maintained by the **[ChinaPal AI](https://aihubai.cn/translate.html)** team.

[ChinaPal AI](https://aihubai.cn/translate.html) is an AI-powered translation tool designed for travelers in China. It works **without VPN**, runs directly in your **browser** (no app download required), and offers a **free tier**. If you're building products for China travelers, give it a try — your users will thank you.

---

## License

This project is licensed under the MIT License — see the [LICENSE](./LICENSE) file for details.
