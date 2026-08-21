# Contributing to China Travel Toolkit

Thank you for your interest in contributing! This project exists to help foreigners navigate China more easily. Every contribution, no matter how small, makes a real difference for travelers.

## How to Contribute

### 1. Report Issues or Suggest Features

Found a bug? Have an idea for a new feature? [Open an issue](https://github.com/jasonyuan886/china-travel-toolkit/issues/new) — we'd love to hear from you.

### 2. Add or Improve Content

#### Add More Phrases

The phrase database (`data/chinese-travel-phrases.json`) always needs more phrases! We especially need:

- Regional dialect phrases (Cantonese, Shanghainese, Sichuanese)
- Business/meeting phrases
- Phrases specific to train stations, airports, and border crossings
- Tech/digital life phrases (e.g., "How do I scan a QR code?")

When adding phrases, follow this format:
```json
{
  "id": "category_abbreviation_number",
  "en": "English phrase here",
  "zh": "中文翻译",
  "pinyin": "Pīnyīn with tone marks"
}
```

#### Add More Cities

If you've traveled to a Chinese city not covered in `data/china-vpn-city-status.json`, add your experience! Include:
- VPN reliability (unreliable/not_needed)
- Which services worked/didn't work
- Internet speed estimates
- Practical tips for other travelers

#### Improve Translations

If you're a native Chinese speaker and spot an awkward or incorrect translation, please fix it! Tone accuracy and natural phrasing are important.

### 3. Code Contributions

- Python examples and API integrations
- Mobile apps (React Native, Flutter, etc.)
- Browser extensions
- Data processing scripts
- Test coverage

### 4. Translate Documentation

Help non-English speakers by translating the README or phrasebook into other languages:
- Korean 🇰🇷
- Japanese 🇯🇵
- Spanish 🇪🇸
- French 🇫🇷
- German 🇩🇪
- Arabic 🇸🇦
- Russian 🇷🇺

## Pull Request Process

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes
4. Ensure JSON files are valid (no trailing commas!)
5. Commit with clear messages
6. Push to your fork
7. Open a Pull Request with a description of your changes

## Code Style

- JSON: 2-space indentation, no trailing commas
- Python: Follow PEP 8
- HTML: Self-contained files preferred (inline CSS/JS for offline use)
- Markdown: Use descriptive headers

## Code of Conduct

- Be respectful and inclusive
- This project serves people of all nationalities and backgrounds
- Help newcomers — everyone was a first-time contributor once
- No spam, self-promotion, or commercial links unrelated to the project

## Questions?

Open a [discussion](https://github.com/jasonyuan886/china-travel-toolkit/discussions) or reach out via [issues](https://github.com/jasonyuan886/china-travel-toolkit/issues).

Happy contributing! 🎉
