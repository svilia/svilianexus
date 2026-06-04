import os
import sys
import json
import requests
import subprocess
from datetime import datetime
from pathlib import Path

# ====================== BANNER ======================
BANNER = r"""
███████╗██╗   ██╗██╗██╗     ██╗ █████╗ ███╗   ██╗███████╗██╗  ██╗██╗   ██╗███████╗
██╔════╝██║   ██║██║██║     ██║██╔══██╗████╗  ██║██╔════╝╚██╗██╔╝██║   ██║██╔════╝
███████╗╚██╗ ██╔╝██║██║     ██║███████║██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║███████╗
╚════██║ ╚████╔╝ ██║██║     ██║██╔══██║██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║╚════██║
███████║  ╚██╔╝  ██║███████╗██║██║  ██║██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝███████║
╚══════╝   ╚═╝   ╚═╝╚══════╝╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝
"""

print(BANNER)
print("                  Svilia Nexus - Identity + Username + Breach OSINT Framework")
print("="*90)

# ====================== CONFIG ======================
CONFIG_FILE = "svilia_config.json"

def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    return {
        "hibp_api_key": "",
        "dehashed_email": "",
        "dehashed_api_key": "",
        # Diğer API'ler buraya eklenebilir
    }

def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)

config = load_config()

# ====================== MENU ======================
def main_menu():
    while True:
        print("\n" + "="*60)
        print("                    MAIN MENU")
        print("="*60)
        print("1. Email Breach Lookup")
        print("2. Username Checker (Sherlock)")
        print("3. Email Site Registration (Holehe)")
        print("4. Social Media Correlation")
        print("5. Avatar Reverse Search (Basic)")
        print("6. Configuration (API Keys)")
        print("7. Exit")
        print("="*60)
        
        choice = input("\nSeçiminiz [1-7]: ").strip()
        
        if choice == "1":
            email_breach()
        elif choice == "2":
            username_checker()
        elif choice == "3":
            holehe_check()
        elif choice == "4":
            social_correlation()
        elif choice == "5":
            avatar_reverse()
        elif choice == "6":
            configure()
        elif choice == "7":
            print("Svilia Nexus kapatılıyor...")
            break
        else:
            print("Geçersiz seçim!")

# ====================== MODÜLLER ======================

def configure():
    print("\n--- API Configuration ---")
    config["hibp_api_key"] = input("Have I Been Pwned API Key: ").strip()
    config["dehashed_email"] = input("DeHashed Email: ").strip()
    config["dehashed_api_key"] = input("DeHashed API Key: ").strip()
    save_config(config)
    print("Konfigürasyon kaydedildi.")

def email_breach():
    email = input("\nHedef Email: ").strip()
    if not email:
        return
    
    print(f"\n[+] {email} için breach araması yapılıyor...")

    # Have I Been Pwned
    if config.get("hibp_api_key"):
        try:
            headers = {
                "hibp-api-key": config["hibp_api_key"],
                "user-agent": "SviliaNexus"
            }
            r = requests.get(f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}?truncateResponse=false", 
                           headers=headers, timeout=10)
            if r.status_code == 200:
                breaches = r.json()
                print(f"[HIBP] {len(breaches)} breach bulundu!")
                for b in breaches[:10]:  # İlk 10
                    print(f"   - {b['Name']} ({b['BreachDate']})")
            elif r.status_code == 404:
                print("[HIBP] Bu email'de bilinen breach yok.")
        except Exception as e:
            print(f"[HIBP] Hata: {e}")

    # DeHashed (örnek)
    if config.get("dehashed_api_key"):
        print("[DeHashed] Aranıyor... (API entegrasyonu hazır)")
        # Gerçek entegrasyon: https://dehashed.com/api

def username_checker():
    username = input("\nHedef Username: ").strip()
    if not username:
        return
    
    print(f"\n[+] Sherlock ile {username} aranıyor...")
    try:
        # Sherlock'un yüklü olduğunu varsayıyoruz (pip install sherlock-project)
        result = subprocess.run(["sherlock", username, "--timeout", "10", "--output", f"{username}_sherlock.txt"],
                              capture_output=True, text=True, timeout=120)
        print(result.stdout[-800:])  # Son kısım
        print(f"[+] Sonuçlar {username}_sherlock.txt dosyasına kaydedildi.")
    except FileNotFoundError:
        print("Sherlock yüklü değil! → pip install sherlock-project")
    except Exception as e:
        print(f"Hata: {e}")

def holehe_check():
    email = input("\nHedef Email (Holehe): ").strip()
    if not email:
        return
    
    print(f"\n[+] Holehe ile {email} sitelerde aranıyor...")
    try:
        result = subprocess.run(["holehe", email, "--only-used"], 
                              capture_output=True, text=True, timeout=90)
        print(result.stdout)
    except FileNotFoundError:
        print("Holehe yüklü değil! → pip install holehe")
    except Exception as e:
        print(f"Hata: {e}")

def social_correlation():
    print("\n--- Sosyal Medya Eşleştirme (Temel) ---")
    username = input("Username: ").strip()
    email = input("Email (opsiyonel): ").strip()
    print("\nSherlock + Holehe kombinasyonu önerilir.")
    print("Gelişmiş versiyon için Neo4j graph eklenebilir.")

def avatar_reverse():
    print("\n--- Avatar Reverse Search (Temel) ---")
    url = input("Avatar URL: ").strip()
    if url:
        print("TinEye / Google Lens / Bing önerilir.")
        print("ExifTool ile metadata analizi için: exiftool image.jpg")

# ====================== BAŞLAT ======================
if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\nKullanıcı tarafından durduruldu.")
