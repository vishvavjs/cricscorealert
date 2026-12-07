# cricscorealert
a cricket score alert system.
Criccscorealert is a real-time cricket score notifier for Windows. It fetches live match updates from Cricbuzz (or ESPN if modified) and sends notifications to your desktop automatically.
## Features  
✅ Get **live** cricket score updates  
✅ Auto **desktop notifications**  
✅ **Minimal setup** – just run & get updates  
✅ Uses **Cricbuzz Scrapping (Python)** (modifiable to use ESPN)  

## Installation & Setup  

### **1. Install Required Libraries**  
First, open **CMD or PowerShell** and run:  
```sh
pip install plyer requests lxml beautifulsoup4
````

### **2. Run the Script**

```sh
python cricketfication_v2.py
```

### **3. Simply Double Click [Cricketification.exe](https://github.com/cu-sanjay/cricket-live-score/releases/download/Windows/CricketFication.exe) and Run.**

## How It Works

* The script **fetches live cricket scores** from Cricbuzz.
* It then **displays the latest score (TOP Match)** using **Windows notifications**.
* It keeps running in the background to **keep you updated**.

### **Modify to Use ESPN**

By default, the script uses **Cricbuzz**. If you prefer **ESPN**, just replace the request URL inside the code with ESPN’s API.

### **Can I run this on Mac or Linux?**

Yes, but you need to replace Windows notifications with:

* **MacOS:** `plyer.platforms.macosx.notification`
* **Linux:** `notify2`

### **Can I stop notifications?**

Yes, you can **exit anytime** by pressing **CTRL+C or 2** in the terminal.

## Future Improvements

* Add support for **favorite teams only**
* Option to set **update frequency**
* GUI version
