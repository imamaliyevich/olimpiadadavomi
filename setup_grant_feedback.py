"""
Setup grant feedback table in database
"""
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# Database connection
DATABASE_URL = os.environ.get("DATABASE_URL")

def setup_grant_feedback():
    """Create grant feedback table"""
    
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    
    # Read SQL file
    with open('create_grant_feedback_table.sql', 'r', encoding='utf-8') as f:
        sql = f.read()
    
    # Execute
    cur.execute(sql)
    conn.commit()
    
    print("✅ Grant feedback table created successfully!")
    
    cur.close()
    conn.close()

if __name__ == "__main__":
    setup_grant_feedback()
