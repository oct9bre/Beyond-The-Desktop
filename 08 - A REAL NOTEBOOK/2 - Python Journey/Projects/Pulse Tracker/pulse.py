import requests
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
import logging
import os
from plyer import notification # إبقاء الاستيراد هنا فقط في الأعلى

# 1. إعداد المسارات المطلقة لضمان العمل في Task Scheduler
BASE_DIR = Path(__file__).resolve().parent
log_path = BASE_DIR / 'pulse.log'
env_path = BASE_DIR / '.env'

# 2. إعداد السجل
logging.basicConfig(
    filename=str(log_path), 
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# 3. تحميل المتغيرات
load_dotenv(dotenv_path=env_path)
WAKA_API_KEY = os.getenv("WAKA_API_KEY")
NOTION_TOKEN = os.getenv("NOTION_TOKEN")

headers = {
    "Authorization": f"Bearer {NOTION_TOKEN}",
    "Content-Type": "application/json",
    "Notion-Version": "2022-06-28"
}

def get_waka_hours():
    url = "https://wakatime.com/api/v1/users/current/summaries?range=today"
    try:
        response = requests.get(url, auth=(WAKA_API_KEY or "", ""), timeout=10)
        data = response.json()['data'][0]['grand_total']
        return round(data['total_seconds'] / 3600, 2)
    except Exception as e:
        logging.error(f"WakaTime Error: {e}")
        return 0.0

def find_database_id():
    url = "https://api.notion.com/v1/search"
    payload = {"query": "Coding Stats", "filter": {"property": "object", "value": "database"}}
    try:
        response = requests.post(url, headers=headers, json=payload)
        results = response.json().get("results", [])
        return results[0]["id"] if results else None
    except:
        return None

def sync_pulse():
    try:
        logging.info("Starting sync pulse process...")
        db_id = find_database_id()
        if not db_id:
            print("❌ Database not found.")
            return

        hours = get_waka_hours()
        today = str(datetime.now().date())
        memory_file = BASE_DIR / "last_celebration.txt"
        
        query_url = f"https://api.notion.com/v1/databases/{db_id}/query"
        filter_payload = {"filter": {"property": "Date", "date": {"equals": today}}}
        
        res = requests.post(query_url, headers=headers, json=filter_payload)
        pages = res.json().get("results", [])

        if pages:
            # تحديث
            url = f"https://api.notion.com/v1/pages/{pages[0]['id']}"
            payload = {"properties": {"Hours": {"number": hours}, "Status": {"select": {"name": "💻 Coding"}}}}
            requests.patch(url, headers=headers, json=payload)
            print(f"✅ Updated: {hours} hrs.")
        else:
            # إنشاء
            url = "https://api.notion.com/v1/pages"
            payload = {
                "parent": {"database_id": db_id},
                "properties": {
                    "Day": {"title": [{"text": {"content": f"Session {today}"}}]},
                    "Date": {"date": {"start": today}},
                    "Hours": {"number": hours},
                    "Status": {"select": {"name": "💻 Coding"}}
                }
            }
            requests.post(url, headers=headers, json=payload)
            print(f"✅ Created: {hours} hrs.")

        # 🥳 منطقة الاحتفال (خارج شروط Notion لضمان العمل دائماً)
        target_hours = 4.0 
        if hours >= target_hours:
            # قراءة آخر تاريخ احتفال
            last_date = ""
            if memory_file.exists():
                last_date = memory_file.read_text().strip()

            # الاحتفال فقط إذا لم نكن قد احتفلنا اليوم
            if last_date != today:
                if notification.notify:
                    notification.notify(
                    title='🥳 تهانينا يا شريك!',
                    message=f'لقد حققت {hours} ساعة اليوم وتجاوزت الهدف!',
                    timeout=10
                )
                logging.info(f"🏆 Celebration triggered for {today}")
                
                # تسجيل تاريخ اليوم في الذاكرة لكي لا يتكرر
                memory_file.write_text(today)
            else:
                logging.info("Goal already celebrated today. Staying quiet.")

        logging.info(f"Sync complete. Notion updated with {hours} hrs.")

    except Exception as e:
        logging.error(f"Global Sync Error: {e}")

if __name__ == "__main__":
    sync_pulse()