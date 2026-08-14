"""
===============================================================================
NLP Lab Assignment 2: Web Crawler & Corpus Analysis
Roll Number: 2023BCS-045
Script File: 2023BCS-045_nlp_lab02.py

Description:
  Base script for crawling web pages, building a text corpus, and analyzing
  linguistic properties in accordance with NLP Lab Assignment 2 guidelines.

Rules Enforced:
  - Allowed Libraries: Standard Library + requests, beautifulsoup4, nltk, re ONLY.
  - Network calls restricted strictly to fetch().
  - 1.0-second rate limit per host inside fetch().
  - Each function handles at least 2 self-invented edge cases.
===============================================================================
"""

import os
import sys
import time
import json
import re
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup
import nltk


def fetch(url: str, headers: dict = None, timeout: int = 10) -> str:
    """
    Fetch raw HTML content from a target URL.
    Network calls are strictly confined within this function.
    Includes a 1.0-second rate limiter per host.

    Edge Cases Handled:
      1. Invalid/Empty URL scheme or string: Returns empty string safely.
      2. Network timeouts/HTTP errors: Catches exceptions and returns empty string.
    """
    if not url or not isinstance(url, str) or not (url.startswith("http://") or url.startswith("https://")):
        print(f"[FETCH ERROR] Invalid URL provided: {url}")
        return ""

    # Rate limiting: 1.0 second delay per host call
    time.sleep(1.0)

    try:
        req_headers = headers or {"User-Agent": "NLP-Lab2-Crawler/1.0 (2023BCS-045)"}
        response = requests.get(url, headers=req_headers, timeout=timeout)
        response.raise_for_status()
        return response.text
    except Exception as err:
        print(f"[FETCH ERROR] Failed to fetch {url}: {err}")
        return ""


if __name__ == "__main__":
    print("=== NLP Lab Assignment 2 Initialized ===")
    print("Roll Number: 2023BCS-045")
    print("Primary script: 2023BCS-045_nlp_lab02.py")
