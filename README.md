# 🚀 AI Lead Enrichment & Personalized Outreach Engine

A fully automated, end-to-end AI SaaS platform that scrapes target companies, enriches them with AI insights, writes personalized B2B cold emails, and manages the entire pipeline via a modern web dashboard.

## 🌟 Key Features
- **Automated Web Scraping:** Uses Playwright to extract target data from the web safely and reliably.
- **Local AI Personalization:** Leverages Ollama (Llama 3.2) to write highly customized, 1-to-1 cold emails for every single lead.
- **Real-Time Web Dashboard:** Built with Streamlit for a beautiful, responsive UI to monitor campaigns and manage leads.
- **Persistent Database:** Saves all leads, insights, and email drafts to a local SQLite database for CRM integration.
- **Zero-Cost Infrastructure:** Runs entirely on local hardware using open-source models, eliminating expensive API fees.

## 🛠️ Tech Stack
- **Frontend:** Streamlit (Python)
- **Scraping:** Playwright (Chromium)
- **AI Engine:** Ollama (Llama 3.2 1B / Phi-3)
- **Database:** SQLite

## 🏃 How to Run Locally

1. **Install Ollama & Pull Models:**
   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ollama pull llama3.2:1b
