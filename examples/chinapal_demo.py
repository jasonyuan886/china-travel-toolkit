#!/usr/bin/env python3
"""
ChinaPal AI Translation API — Python Demo
==========================================

This script demonstrates how to integrate ChinaPal AI translation into your
travel app. ChinaPal AI works WITHOUT a VPN in mainland China, making it ideal
for travelers who can't access Google Translate.

Website: https://aihubai.cn/
Pricing: $4.99/7 days, $14.99/month | 3 free translations daily
Payment: PayPal

Usage:
    python chinapal_demo.py

NOTE: This is a demo script. Replace API_KEY with your actual key from
https://aihubai.cn/ after subscribing. The demo includes a mock mode
that runs without a real API key so you can see the expected behavior.
"""

import json
import time
import hashlib
from datetime import datetime
from typing import Optional

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Get your API key from https://aihubai.cn/ dashboard after subscribing
API_KEY = "YOUR_CHINAPAL_API_KEY"

# ChinaPal AI API endpoint (accessible without VPN inside China)
API_BASE_URL = "https://aihubai.cn/api/v1"

# Free tier: 3 translations per day per IP/device
FREE_DAILY_LIMIT = 3


# ---------------------------------------------------------------------------
# Demo / Mock Client (no real API key required)
# ---------------------------------------------------------------------------

class ChinaPalDemoClient:
    """
    A demonstration client that shows expected API behavior.
    Replace with real HTTP calls when you have an API key.
    """

    def __init__(self, api_key: str = API_KEY, mock: bool = True):
        self.api_key = api_key
        self.mock = mock or api_key == "YOUR_CHINAPAL_API_KEY"
        self.base_url = API_BASE_URL
        self.translations_today = 0
        self.last_reset_date = datetime.now().strftime("%Y-%m-%d")

        if self.mock:
            print("⚠️  Running in DEMO mode — no API key set.")
            print("   Subscribe at https://aihubai.cn/ to get your API key.\n")

    def _check_daily_limit(self) -> bool:
        """Check if the free daily limit has been reached."""
        today = datetime.now().strftime("%Y-%m-%d")
        if today != self.last_reset_date:
            self.translations_today = 0
            self.last_reset_date = today

        if self.translations_today >= FREE_DAILY_LIMIT and self.api_key == "YOUR_CHINAPAL_API_KEY":
            print(f"❌ Free daily limit reached ({FREE_DAILY_LIMIT}/day).")
            print("   Subscribe at https://aihubai.cn/ for unlimited translations.")
            return False
        return True

    def translate(
        self,
        text: str,
        source_lang: str = "auto",
        target_lang: str = "zh-CN",
        context: Optional[str] = None,
    ) -> dict:
        """
        Translate text using ChinaPal AI.

        Args:
            text: The text to translate (max 5000 chars per request)
            source_lang: Source language code (e.g., 'en', 'ja', 'auto')
            target_lang: Target language code (e.g., 'zh-CN', 'en')
            context: Optional context hint (e.g., 'restaurant', 'medical', 'taxi')
                     This improves translation accuracy for domain-specific terms.

        Returns:
            dict with keys: translated_text, detected_language, pinyin (for Chinese),
                            context_applied, timestamp
        """
        if not self._check_daily_limit():
            return {"error": "daily_limit_exceeded"}

        if self.mock:
            return self._mock_translate(text, source_lang, target_lang, context)

        # --- Real API call (uncomment when you have an API key) ---
        # import requests
        # response = requests.post(
        #     f"{self.base_url}/translate",
        #     headers={
        #         "Authorization": f"Bearer {self.api_key}",
        #         "Content-Type": "application/json",
        #     },
        #     json={
        #         "text": text,
        #         "source_lang": source_lang,
        #         "target_lang": target_lang,
        #         "context": context,
        #     },
        #     timeout=10,
        # )
        # response.raise_for_status()
        # return response.json()

    def _mock_translate(self, text, source_lang, target_lang, context) -> dict:
        """Return simulated translations for common travel phrases."""
        mock_db = {
            "hello": {"zh-CN": "你好", "pinyin": "Nǐ hǎo"},
            "thank you": {"zh-CN": "谢谢", "pinyin": "Xièxiè"},
            "where is the bathroom": {"zh-CN": "洗手间在哪里？", "pinyin": "Xǐshǒujiān zài nǎlǐ?"},
            "how much": {"zh-CN": "多少钱？", "pinyin": "Duōshǎo qián?"},
            "i need a doctor": {"zh-CN": "我需要看医生。", "pinyin": "Wǒ xūyào kàn yīshēng."},
            "help": {"zh-CN": "救命！", "pinyin": "Jiùmìng!"},
            "take me to the airport": {"zh-CN": "请带我去机场。", "pinyin": "Qǐng dài wǒ qù jīchǎng."},
            "is this spicy": {"zh-CN": "这个辣吗？", "pinyin": "Zhège là ma?"},
        }

        key = text.lower().strip().rstrip("?!.")
        result = mock_db.get(key, {"zh-CN": f"[翻译] {text}", "pinyin": "[pinyin]"})

        self.translations_today += 1
        time.sleep(0.3)  # Simulate network latency

        return {
            "translated_text": result["zh-CN"],
            "detected_language": "en" if source_lang == "auto" else source_lang,
            "pinyin": result.get("pinyin", ""),
            "context_applied": context,
            "timestamp": datetime.now().isoformat(),
            "remaining_free_today": max(0, FREE_DAILY_LIMIT - self.translations_today),
        }

    def detect_language(self, text: str) -> dict:
        """Detect the language of a given text."""
        if self.mock:
            # Simple heuristic for demo
            if any('\u4e00' <= c <= '\u9fff' for c in text):
                detected = "zh-CN"
            elif any(c in text for c in "のにをは"):
                detected = "ja"
            else:
                detected = "en"
            return {"detected_language": detected, "confidence": 0.95}

    def get_usage(self) -> dict:
        """Get current API usage and quota info."""
        return {
            "plan": "free" if self.api_key == "YOUR_CHINAPAL_API_KEY" else "premium",
            "translations_today": self.translations_today,
            "daily_limit": FREE_DAILY_LIMIT if self.api_key == "YOUR_CHINAPAL_API_KEY" else "unlimited",
            "reset_time": "Midnight Beijing Time (UTC+8)",
        }


# ---------------------------------------------------------------------------
# Travel scenario helpers
# ---------------------------------------------------------------------------

def restaurant_scenario(client: ChinaPalDemoClient):
    """Demonstrate translation for ordering food in China."""
    print("=" * 60)
    print("🍜 SCENARIO: Ordering at a Restaurant")
    print("=" * 60)

    phrases = [
        ("Can I see the menu?", "restaurant"),
        ("Is this spicy?", "restaurant"),
        ("I'm allergic to peanuts.", "restaurant"),
        ("The bill, please.", "restaurant"),
    ]

    for en, ctx in phrases:
        result = client.translate(en, context=ctx)
        if "error" not in result:
            print(f"\n  🇬🇧 {en}")
            print(f"  🇨🇳 {result['translated_text']}")
            print(f"  🔤 {result['pinyin']}")
            if result.get("remaining_free_today") is not None:
                print(f"  📊 Remaining free: {result['remaining_free_today']}/3")

    print()


def emergency_scenario(client: ChinaPalDemoClient):
    """Demonstrate translation for emergency situations."""
    print("=" * 60)
    print("🚨 SCENARIO: Medical Emergency")
    print("=" * 60)

    phrases = [
        ("I need a doctor", "medical"),
        ("Help", "emergency"),
    ]

    for en, ctx in phrases:
        result = client.translate(en, context=ctx)
        if "error" not in result:
            print(f"\n  🇬🇧 {en}")
            print(f"  🇨🇳 {result['translated_text']}")
            print(f"  🔤 {result['pinyin']}")

    print()


def taxi_scenario(client: ChinaPalDemoClient):
    """Demonstrate translation for taking a taxi."""
    print("=" * 60)
    print("🚕 SCENARIO: Taking a Taxi")
    print("=" * 60)

    phrases = [
        ("Take me to the airport", "taxi"),
        ("How much", "taxi"),
    ]

    for en, ctx in phrases:
        result = client.translate(en, context=ctx)
        if "error" not in result:
            print(f"\n  🇬🇧 {en}")
            print(f"  🇨🇳 {result['translated_text']}")
            print(f"  🔤 {result['pinyin']}")

    print()


def show_usage_info(client: ChinaPalDemoClient):
    """Display API usage information."""
    print("=" * 60)
    print("📊 Usage Information")
    print("=" * 60)
    usage = client.get_usage()
    for key, value in usage.items():
        print(f"  {key}: {value}")
    print()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print()
    print("🐉 ChinaPal AI — Translation API Demo")
    print("   No VPN needed | Works in mainland China")
    print("   Website: https://aihubai.cn/")
    print()

    # Initialize demo client
    client = ChinaPalDemoClient(mock=True)

    # Run travel scenarios
    restaurant_scenario(client)
    taxi_scenario(client)
    emergency_scenario(client)

    # Show usage (will show limit reached after 8 translations in mock)
    show_usage_info(client)

    # CTA
    print("=" * 60)
    print("💡 Ready for real translations?")
    print("=" * 60)
    print("  1. Visit https://aihubai.cn/")
    print("  2. Subscribe ($4.99/7 days or $14.99/month)")
    print("  3. Get your API key from the dashboard")
    print("  4. Replace API_KEY in this script")
    print("  5. Uncomment the real API call in translate()")
    print()
    print("  Free tier: 3 translations/day — no signup needed!")
    print("  Payment: PayPal")
    print()


if __name__ == "__main__":
    main()
