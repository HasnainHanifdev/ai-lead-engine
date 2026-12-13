import sqlite3

def init_db():
    """Creates the database and table if they don't exist."""
    conn = sqlite3.connect('leads_database.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT,
            website TEXT,
            ai_insight TEXT,
            personalized_email TEXT,
            status TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_all_leads():
    """Fetches all leads for the dashboard."""
    conn = sqlite3.connect('leads_database.db')
    c = conn.cursor()
    c.execute("SELECT company, website, ai_insight, personalized_email, status FROM leads ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()
    return rows

def clear_database():
    """Clears the table for a fresh campaign."""
    conn = sqlite3.connect('leads_database.db')
    c = conn.cursor()
    c.execute("DELETE FROM leads")
    conn.commit()
    conn.close()
