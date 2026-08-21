# 🇨🇳 China Travel Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Website](https://img.shields.io/badge/website-aihubai.cn-red?style=flat&logo=google-chrome)](https://aihubai.cn/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#-contributing)
[![Last Updated](https://img.shields.io/badge/updated-August%202026-blue.svg)](./data/china-vpn-city-status.json)
[![Made for Travelers](https://img.shields.io/badge/made%20for-travelers%20%F0%9F%8C%8F-orange.svg)](https://aihubai.cn/)

### The complete open-source toolkit for foreigners traveling, living, or building products in China — no VPN required.

---

<p align="center">
  <a href="https://aihubai.cn/"><strong>🌐 Visit ChinaPal AI — AI Translation for China (No VPN Needed)</strong></a>
  <br>
  <sub>3 free translations daily · $4.99/7 days · $14.99/month · PayPal accepted</sub>
</p>

---

## 📋 Table of Contents

- [Why This Toolkit?](#-why-this-toolkit)
- [🚀 Quick Start](#-quick-start)
- [📂 What's Inside](#-whats-inside)
- [🌐 ChinaPal AI — Your Translation Companion](#-chinapal-ai--your-translation-companion)
- [🗺️ Use Cases](#%EF%B8%8F-use-cases)
- [🆚 Why Not Google Translate?](#-why-not-google-translate)
- [🗂️ Data Files](#%EF%B8%8F-data-files)
- [🛠️ Tools & Examples](#%EF%B8%8F-tools--examples)
- [🏙️ City VPN Status](#%EF%B8%8F-city-vpn-status)
- [💡 Tips for Travelers](#-tips-for-travelers)
- [🤝 Contributing](#-contributing)
- [⭐ Star History](#-star-history)
- [📄 License](#-license)

---

## 🤔 Why This Toolkit?

If you're traveling to China, you'll quickly discover that **the Chinese internet is fundamentally different** from what you're used to. Google, Facebook, WhatsApp, Instagram, YouTube, and thousands of other websites are blocked by the Great Firewall (GFW). Google Translate — the go-to translation tool for most travelers — **does not work in China without a VPN**.

This toolkit provides **practical, offline-first resources** to help you navigate China with confidence:

- ✅ **155 essential travel phrases** in Chinese with pinyin — searchable, categorized
- ✅ **Offline HTML phrasebook** — open in any browser, no internet required
- ✅ **VPN status by city** — know what to expect before you land
- ✅ **Blocked sites database** — what's blocked and what works instead
- ✅ **Python API demo** — integrate ChinaPal AI translation into your own app
- ✅ **Battle-tested tips** — payments, maps, communication, and more

Whether you're a tourist, expat, digital nomad, or developer building for the China market, these resources will **save you hours of research**.

---

## 🚀 Quick Start

### For Travelers (No Coding Required)

1. **🌐 [Open ChinaPal AI](https://aihubai.cn/)** — Free AI translation, no VPN, no signup (3 free translations/day)
2. **📖 [Open the Offline Phrasebook](./tools/offline-phrasebook.html)** — Download this HTML file to your phone before your trip
3. **📱 Download WeChat & Alipay** — Essential for communication and payments
4. **🗺️ Install Amap (Gaode Maps)** — The best map app that works in China

### For Developers

```bash
# Clone the repository
git clone https://github.com/jasonyuan886/china-travel-toolkit.git
cd china-travel-toolkit

# Try the Python demo
pip install requests  # only needed for real API calls
python examples/chinapal_demo.py

# Use the phrase data in your app
import json
with open('data/chinese-travel-phrases.json') as f:
    phrases = json.load(f)
restaurant_phrases = phrases['categories']['restaurant']
```

---

## 📂 What's Inside

```
china-travel-toolkit/
├── README.md                              # You are here
├── LICENSE                                # MIT License
├── blocked-sites.json                     # What's blocked in China + alternatives
├── alternatives.json                      # Alternative tools that work in China
├── data/
│   ├── chinese-travel-phrases.json        # 155 phrases: EN → 中文 + pinyin
│   └── china-vpn-city-status.json         # VPN/internet status for 16 cities
├── tools/
│   └── offline-phrasebook.html            # Self-contained offline phrasebook
└── examples/
    └── chinapal_demo.py                   # Python API integration demo
```

---

## 🌐 ChinaPal AI — Your Translation Companion

<div align="center">
  <table>
    <tr>
      <td align="center" width="50%">
        <h3>🌐 No VPN Needed</h3>
        <p>ChinaPal AI runs on servers <strong>inside mainland China</strong>. It works on any internet connection — hotel WiFi, airport, cellular — without a VPN.</p>
      </td>
      <td align="center" width="50%">
        <h3>🤖 AI-Powered</h3>
        <p>Context-aware translations that understand travel scenarios. Get accurate translations for menus, signs, medical instructions, and conversations.</p>
      </td>
    </tr>
    <tr>
      <td align="center">
        <h3>🔒 Private & Secure</h3>
        <p>Your translations are not stored or shared. No account required for the free tier. Just open the website and start translating.</p>
      </td>
      <td align="center">
        <h3>💳 Easy Payment</h3>
        <p>Pay with PayPal — no Chinese bank account needed. $4.99 for 7 days or $14.99/month. Cancel anytime.</p>
      </td>
    </tr>
  </table>
</div>

### 👉 [Start Translating Now → https://aihubai.cn/](https://aihubai.cn/)

> **Free tier:** 3 translations per day, no signup. Perfect for occasional use.
> **Premium:** Unlimited translations for just **$4.99/week** or **$14.99/month**.

---

## 🗺️ Use Cases

### 🍜 Ordering Food
Point your camera at a Chinese menu or type in what you want. ChinaPal AI understands food names, dietary restrictions, and spice levels. Don't accidentally order chicken feet when you wanted kung pao chicken!

> *"Is this spicy?" → 这个辣吗？*

### 🚕 Taking Taxis & Rideshare
Show your destination to the driver in Chinese. No more confusion about where you're going. Works with Didi, taxi drivers, and anyone on the street.

> *"Take me to Beijing Capital Airport, Terminal 3." → 请带我去北京首都机场T3航站楼。*

### 🏥 Medical Emergencies
Communicate symptoms and allergies to doctors and pharmacists. In an emergency, every second counts — don't let language be a barrier.

> *"I'm allergic to penicillin." → 我对青霉素过敏。*

> ⚠️ **Emergency numbers:** Police 110 · Ambulance 120 · Fire 119

### 🛍️ Shopping & Bargaining
Ask prices, check sizes, and negotiate with confidence. From silk markets to malls, communicate exactly what you want.

> *"Can you give me a discount?" → 可以便宜一点吗？*

### 🏨 Hotel Check-in
Communicate your reservation details, request extra towels, report issues with your room, or ask for a late checkout.

### 🚉 Navigating Public Transit
Read subway signs, ask for directions, buy train tickets, and understand announcements. China's high-speed rail network is amazing — but the signs can be confusing!

### 💬 Making Friends
Break the ice with locals. Even a few words in Chinese goes a long way. Chinese people love when foreigners try to speak their language!

---

## 🆚 Why Not Google Translate?

| Feature | Google Translate | ChinaPal AI |
|---------|-----------------|-------------|
| **Works without VPN** | ❌ Blocked in China | ✅ Yes, always |
| **Requires Google account** | Sometimes | ❌ No signup needed |
| **Offline mode** | Limited language packs | ✅ HTML phrasebook included |
| **China-specific context** | Generic | ✅ Travel-tuned for China |
| **Pinyin support** | ❌ No | ✅ Yes |
| **Payment** | Free | Free (3/day) or $4.99/week |
| **Works on hotel WiFi** | ❌ Usually blocked | ✅ Yes |
| **Privacy** | Google data collection | ✅ No data storage |

**The bottom line:** Google Translate is a great tool — when you can access it. In China, you can't. ChinaPal AI is built specifically for the Chinese internet ecosystem and works reliably on every connection.

---

## 🗂️ Data Files

### 📖 Chinese Travel Phrases (`data/chinese-travel-phrases.json`)

155 essential phrases organized into 6 categories:

| Category | Count | Example |
|----------|-------|---------|
| 🍜 Restaurant | 25 | "Is this spicy?" |
| 🚕 Transportation | 25 | "Take me to this address" |
| 🛍️ Shopping | 25 | "How much does this cost?" |
| 🚨 Emergency | 25 | "Call an ambulance!" |
| 🏨 Hotel | 25 | "I have a reservation" |
| 💬 General | 30 | "Hello, thank you, goodbye" |

Each phrase includes English, Chinese characters, and pinyin:

```json
{
  "id": "r6",
  "en": "Is this spicy?",
  "zh": "这个辣吗？",
  "pinyin": "Zhège là ma?"
}
```

### 🏙️ VPN Status by City (`data/china-vpn-city-status.json`)

Internet accessibility data for 16 major destinations:

- **Tier 1 cities:** Beijing, Shanghai, Guangzhou, Shenzhen
- **Popular destinations:** Chengdu, Hangzhou, Xi'an, Suzhou, Chongqing
- **Scenic areas:** Lijiang, Guilin, Kunming, Sanya, Harbin
- **Special regions:** Hong Kong, Macau

Each entry includes VPN reliability, blocked services status, internet speed, WiFi availability, and practical tips.

### 🚫 Blocked Sites Database (`blocked-sites.json`)

A comprehensive, category-organized database of services blocked or restricted in mainland China, with recommended alternatives.

### 🔄 Alternatives Database (`alternatives.json`)

Curated list of China-native alternatives for common Western tools and services.

---

## 🛠️ Tools & Examples

### 📖 Offline Phrasebook (`tools/offline-phrasebook.html`)

A **self-contained HTML file** that works in any browser — no internet connection required. Features:

- 🔍 Instant search across all 155 phrases
- 🏷️ Category tabs for quick filtering
- 🔊 Text-to-speech (uses your device's Chinese voice)
- 📱 Mobile-friendly, responsive design
- 🚨 Emergency numbers always visible
- 🎯 Tap any phrase to see it in large text (show to locals!)

**How to use:** Download the file before your trip, open it in your phone's browser, and you're ready. Add it to your home screen for app-like experience.

### 🐍 Python API Demo (`examples/chinapal_demo.py`)

A complete demo showing how to integrate ChinaPal AI translation into your Python application:

```bash
python examples/chinapal_demo.py
```

Features:
- Mock mode that runs without an API key
- Real API integration code (just add your key)
- Travel scenario demonstrations (restaurant, taxi, emergency)
- Daily quota tracking
- Context-aware translation hints

---

## 🏙️ City VPN Status

Quick reference for major Chinese cities:

| City | VPN | Google | WhatsApp | Internet Speed |
|------|-----|--------|----------|----------------|
| Beijing | 🔴 Unreliable | ❌ Blocked | ❌ Blocked | 50-200 Mbps |
| Shanghai | 🔴 Unreliable | ❌ Blocked | ❌ Blocked | 100-500 Mbps |
| Guangzhou | 🔴 Unreliable | ❌ Blocked | ❌ Blocked | 100-300 Mbps |
| Shenzhen | 🔴 Unreliable | ❌ Blocked | ❌ Blocked | 200-1000 Mbps |
| Chengdu | 🔴 Unreliable | ❌ Blocked | ❌ Blocked | 50-200 Mbps |
| Hong Kong | 🟢 Not needed | ✅ Works | ✅ Works | 100-1000 Mbps |
| Macau | 🟢 Not needed | ✅ Works | ✅ Works | 100-500 Mbps |

> **Key takeaway:** Don't rely on VPNs in mainland China. Use China-native tools like [ChinaPal AI](https://aihubai.cn/) for translation, Amap for maps, and WeChat/Alipay for payments.

See [`data/china-vpn-city-status.json`](./data/china-vpn-city-status.json) for full details including tips for each city.

---

## 💡 Tips for Travelers

### 📱 Essential Apps to Download Before You Arrive

| App | Purpose | iOS / Android |
|-----|---------|---------------|
| **WeChat (微信)** | Messaging, payments, social | Both |
| **Alipay (支付宝)** | Mobile payments | Both |
| **Amap (高德地图)** | Maps & navigation | Both |
| **Didi (滴滴出行)** | Ride-hailing | Both |
| **ChinaPal AI** | Translation (web) | [aihubai.cn](https://aihubai.cn/) |
| **Ctrip/Trip.com** | Hotel & train booking | Both |
| **Meituan (美团)** | Food delivery & reviews | Both |

### 💳 Payment Tips

- **Alipay** now supports binding international Visa/Mastercard for tourists
- **WeChat Pay** also supports international cards (with limits)
- Always carry some cash (RMB) as backup, especially in smaller cities
- Major hotels and restaurants accept credit cards, but street vendors don't

### 📶 Connectivity

- Buy a local SIM card at the airport (China Mobile/Unicom/Telecom)
- eSIM options are available for supported phones
- International roaming is expensive — a local SIM is much cheaper
- Free WiFi is widely available in cafes, malls, and hotels

### 🗣️ Communication

- Download the offline phrasebook before your trip
- Save your hotel's address in Chinese characters
- Learn to say "你好" (nǐ hǎo = hello) and "谢谢" (xiè xiè = thank you)
- Screenshots of Chinese addresses are invaluable for taxi drivers

### 🏥 Health & Safety

- Save emergency numbers: 110 (police), 120 (ambulance), 119 (fire)
- Keep your passport with you — it's required by law
- Travel insurance is strongly recommended
- Pharmacies (药店) are everywhere and can help with minor ailments

---

## 🤝 Contributing

Contributions are **welcome and greatly appreciated!** This is a community project, and your help makes it better for every traveler to China.

### How to Contribute

1. **🍴 Fork the repo**
2. **🌿 Create a branch:** `git checkout -b feature/my-feature`
3. **💾 Commit changes:** `git commit -m 'Add some feature'`
4. **📤 Push:** `git push origin feature/my-feature`
5. **🔀 Open a Pull Request**

### Ideas for Contributions

- 🌐 Add more phrases (especially for local dialects or specific situations)
- 🏙️ Add more cities to the VPN status database
- 🌍 Translate this README into other languages (Korean, Japanese, etc.)
- 📱 Build a mobile app version of the phrasebook
- 🐛 Report bugs or suggest improvements
- 📝 Share your China travel tips in Issues

### Good First Issues

Check out our [good first issues](https://github.com/jasonyuan886/china-travel-toolkit/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) — they're a great place to start contributing!

### Code of Conduct

Be respectful, inclusive, and helpful. This project serves travelers from all backgrounds and nationalities.

---

## ⭐ Star History

If this toolkit helps you, please give it a ⭐ — it helps other travelers find it too!

[![Star History Chart](https://api.star-history.com/svg?repos=jasonyuan886/china-travel-toolkit&type=Date)](https://star-history.com/#jasonyuan886/china-travel-toolkit&Date)

---

## 🙏 Acknowledgments

- All the contributors who have helped improve this toolkit
- The open-source community for their invaluable tools and data
- Every traveler who shares their experiences to help others

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](./LICENSE) file for details.

---

<div align="center">
  <p>
    <strong>Ready for your China adventure?</strong><br>
    <a href="https://aihubai.cn/">Start using ChinaPal AI →</a>
  </p>
  <p>
    <sub>Made with ❤️ for travelers in China · No VPN required · 3 free translations daily</sub>
  </p>
</div>
