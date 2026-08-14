# Project Coding & Architectural Rules

## 1. Permitted Libraries
- **Allowed Libraries**:
  - Python Standard Library (`os`, `sys`, `json`, `time`, `urllib`, `re`, `math`, `collections`, etc.)
  - `requests`
  - `beautifulsoup4` (`bs4`)
  - `html5lib`, `lxml` (as parsers for `bs4`)
  - `nltk`
  - `re`
- **STRICT PROHIBITION**: No heavy external frameworks or unapproved third-party data processing libraries (e.g. `pandas`, `numpy`, `scrapy`, `selenium`, `playwright`, `polars`, etc.).

---

## 2. Network Scrape Boundaries
- Network calls (HTTP GET/POST requests) are **STRICTLY RESTRICTED** to the `fetch()` function inside `2023BCS-045_nlp_lab02.py`.
- No other function or script block may issue direct network calls. All analysis, text parsing, and processing must operate on cached local files.

---

## 3. Host Rate-Limiting
- A minimum delay of **1.0 second** per host must be enforced within the `fetch()` function to maintain ethical crawling practices.

---

## 4. Self-Invented Edge Cases Requirement
- **EVERY** written function must explicitly identify, handle, and document at least **2 self-invented edge cases** (e.g., empty inputs, malformed HTML, unexpected data types, missing keys, network timeouts, invalid encoding).

---

## 5. Output Formatting Requirement
- For every assignment question (Q1, Q2, etc.), clear, formatted `print()` statements must be used to display results during execution, rather than relying solely on inline code comments or silent return values.

---

## 6. LLM Tracking & Logging Rule
- Every time an LLM (such as Antigravity AI) assists with generating, debugging, or optimizing code or solutions, the prompt used and the resulting outcome **MUST** be logged or appended to `2023BCS-045_nlp_lab02_llm.md`.
