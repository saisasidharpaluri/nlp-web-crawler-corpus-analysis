# Web Crawler & Corpus Analysis (NLP Lab Assignment 2)

**Student Name**: Sasidhar Paluri  
**Roll Number**: 2023BCS-045  
**Course**: Natural Language Processing - Lab 2  

---

## 📌 Project Overview
This repository contains the implementation for **NLP Lab Assignment 2: Web Crawler & Corpus Analysis**. The goal of this assignment is to construct a web crawler, collect web pages into a structured corpus, extract cleaned textual content, and perform corpus linguistics analysis using standard NLP tools.

---

## 📁 Repository Structure
```
.
├── 2023BCS-045_nlp_lab02.py      # Primary Python script containing all crawler & analysis logic
├── 2023BCS-045_nlp_lab02_llm.md  # Comprehensive LLM prompt usage log and reflections
├── PROJECT_RULES.md              # Project constraints, coding standard rules, and boundaries
├── README.md                     # Repository documentation and progress tracking
├── corpus/
│   ├── pages.jsonl               # Metadata registry for crawled pages (JSON Lines format)
│   └── text/                     # Extracted and cleaned text documents per page
└── .agents/
    └── rules/                    # Internal agent rules for LLM logging compliance
```

---

## ⚙️ Environment & Dependencies
The project operates under strict dependency constraints:
- **Python Standard Libraries**: `os`, `sys`, `json`, `time`, `re`, `urllib`, etc.
- **Allowed External Packages**:
  - `requests` (for HTTP fetching inside `fetch()`)
  - `beautifulsoup4` (`bs4`), `lxml`, `html5lib` (for HTML parsing)
  - `nltk` (for tokenization, stopword filtering, and text processing)

To install the required dependencies:
```bash
pip install beautifulsoup4 lxml html5lib requests nltk
```

---

## 📐 Coding Rules & Constraints
1. **Network Boundary**: Network calls are strictly restricted to `fetch()`. No other function may issue network requests.
2. **Rate Limiting**: 1.0-second delay per host enforced inside `fetch()`.
3. **Edge Case Handling**: Every function includes handling for at least **2 self-invented edge cases**.
4. **Question Outputs**: All assignment output questions (Q1, Q2, etc.) print clear formatted answers upon script execution.
5. **LLM Logging**: Every LLM interaction is recorded in `2023BCS-045_nlp_lab02_llm.md`.

---

## 🔄 Commit & Maintenance History
- **Initial Setup**: Repository setup, directory structure (`corpus/`), base script (`2023BCS-045_nlp_lab02.py`), rules (`PROJECT_RULES.md`), LLM logger (`2023BCS-045_nlp_lab02_llm.md`), and remote repository linking.
