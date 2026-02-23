import requests
from bs4 import BeautifulSoup
import csv
import os
from datetime import datetime
import subprocess

# --- CONFIGURATION ---
# Example: Scraping technology news from a site
TARGET_URL = "https://dev.to/t/news"
CSV_FILE = "C:/Users/Md Noyon/.openclaw/workspace/auto-scraper/scraped_data.csv"

def scrape_data():
    print(f"[{datetime.now()}] Starting scrape...")
    try:
        response = requests.get(TARGET_URL)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Simple extraction example (dev.to article titles)
        articles = soup.find_all('h3', class_='crayons-story__title')
        
        data_to_save = []
        for article in articles:
            title = article.text.strip()
            link = "https://dev.to" + article.find('a')['href']
            data_to_save.append([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), title, link])
        
        # Save to CSV
        file_exists = os.path.isfile(CSV_FILE)
        with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(['Timestamp', 'Title', 'Link'])
            writer.writerows(data_to_save)
            
        print(f"Successfully scraped {len(data_to_save)} items.")
        return True
    except Exception as e:
        print(f"Scraping error: {e}")
        return False

def git_auto_commit():
    print("Starting GitHub auto-commit...")
    try:
        os.chdir("C:/Users/Md Noyon/.openclaw/workspace/auto-scraper")
        
        # Check if git is initialized
        if not os.path.exists(".git"):
            subprocess.run(["git", "init"], check=True)
            
        subprocess.run(["git", "add", "."], check=True)
        
        # Only commit if there are changes
        status = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
        if status.stdout:
            commit_msg = f"Auto-update data: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            subprocess.run(["git", "commit", "-m", commit_msg], check=True)
            print("Changes committed to local Git.")
            # Note: 'git push' would go here if remote is set up
        else:
            print("No changes to commit.")
            
    except Exception as e:
        print(f"Git error: {e}")

if __name__ == "__main__":
    if scrape_data():
        git_auto_commit()
