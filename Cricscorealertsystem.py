import requests
from bs4 import BeautifulSoup
import time
import threading
from plyer import notification

def fetch_top_match():
    url = "https://www.cricbuzz.com/cricket-match/live-scores"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        return None

    soup = BeautifulSoup(response.text, "html.parser")
    match = soup.find("div", class_="cb-mtch-lst cb-col cb-col-100 cb-tms-itm")
    
    if not match:
        return None
    
    try:
        series = match.find_previous("h2", class_="cb-lv-grn-strip").text.strip()
        teams_info = match.find("h3").text.strip()
        match_details = match.find("span", class_="text-gray").text.strip()
        score_divs = match.find_all("div", class_="cb-ovr-flo")

        team1 = score_divs[0].text.strip() if len(score_divs) > 0 else "No Data"
        score1 = score_divs[1].text.strip() if len(score_divs) > 1 else ""
        team2 = score_divs[2].text.strip() if len(score_divs) > 2 else "No Data"
        score2 = score_divs[3].text.strip() if len(score_divs) > 3 else ""

        match_status = match.find("div", class_="cb-text-live").text.strip() if match.find("div", class_="cb-text-live") else "Status Not Available"

        if score2 == "":
            score_display = f"{team1}  {score1}  🆚  {team2} (Yet to Play)"
        else:
            score_display = f"{team1}  {score1}  🆚  {team2}  {score2}"

        return {
            "series": series,
            "teams": teams_info,
            "details": match_details,
            "score": score_display,
            "status": match_status
        }
    except AttributeError:
        return None

def notify_user(match):
    title = f"🏏 {match['series']}"
    message = f"{match['teams']}\n📍 {match['details']}\n📊 {match['score']}\n🔔 {match['status']}"
    
    notification.notify(
        title=title,
        message=message,
        timeout=8
    )

def user_controls():
    global running, notification_interval
    while running:
        print("\n1️⃣ Change Notification Frequency\n2️⃣ Stop Notifications\n3️⃣ Exit Program")
        choice = input("Select an option (1/2/3): ")
        if choice == "1":
            try:
                new_interval = int(input("Enter new frequency (seconds): "))
                if new_interval > 0:
                    notification_interval = new_interval
                    print(f"✅ Notification frequency set to {new_interval} seconds.")
            except ValueError:
                print("❌ Invalid input. Please enter a number.")
        elif choice == "2":
            print("🛑 Stopping Notifications...")
            running = False
        elif choice == "3":
            print("🚪 Exiting Program...")
            running = False
            exit()
        else:
            print("❌ Invalid choice. Try again.")

def main():
    global running, notification_interval
    running = True
    notification_interval = 60
    last_update = ""

    threading.Thread(target=user_controls, daemon=True).start()
    
    while running:
        match = fetch_top_match()
        if match:
            current_update = match['score'] + match['status']
            if current_update != last_update:
                notify_user(match)
                print(f"\n🏏 {match['series']}\n{match['teams']}\n📍 {match['details']}\n📊 {match['score']}\n🔔 {match['status']}")
                last_update = current_update
        else:
            print("⚠️ No live matches found or network issue.")
        
        time.sleep(notification_interval)

if __name__ == "__main__":
    main()
