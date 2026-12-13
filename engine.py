import ollama
import sqlite3
from playwright.sync_api import sync_playwright

def run_campaign(num_leads):
    """Scrapes the web, generates AI emails, and saves to DB."""
    print(f"🚀 Starting campaign to scrape {num_leads} leads...")
    
    # 1. SCRAPE (Using a safe sandbox site for the portfolio demo)
    targets = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://books.toscrape.com/")
        
        # Extract book titles (pretending they are company names for the demo)
        items = page.locator("article.product_pod h3 a").all()
        for item in items[:num_leads]:
            targets.append({
                "company": item.text_content(),
                "website": "https://books.toscrape.com/" + item.get_attribute("href")
            })
        browser.close()

    print(f"🕷️ Scraped {len(targets)} targets. Now generating AI emails...")

    # 2. AI ENRICHMENT
    for target in targets:
        prompt = f"""
        Write a 1-sentence cold email to {target['company']} 
        offering AI Automation Services. Mention their site:{target['website']}.
        No markdown, just raw text.
        """
        
        response = ollama.chat(model='llama3.2:1b', messages=[{'role': 'user', 'content': prompt}])
        email_text = response['message']['content'].strip()

        # 3. SAVE TO DATABASE
        conn = sqlite3.connect('leads_database.db')
        c = conn.cursor()
        c.execute('''
            INSERT INTO leads (company, website, ai_insight, personalized_email, status)
            VALUES (?, ?, ?, ?, ?)
        ''', (target['company'], target['website'], "Scraped from directory", email_text, "✅ Approved"))
        conn.commit()
        conn.close()
        
    print("✅ Campaign Complete!")
