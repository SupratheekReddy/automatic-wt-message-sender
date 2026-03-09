import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# --- CONFIGURATION ---
# This part now reads from your text file
def load_numbers():
    filename = "numbers.txt"
    if os.path.exists(filename):
        with open(filename, "r") as f:
            # strip() removes spaces/newlines, and we ignore empty lines
            return [line.strip() for line in f if line.strip()]
    else:
        print(f"Error: {filename} not found in the folder!")
        return []

numbers = load_numbers()
message = "Hello! This is an automated message."

# Use your existing wait time
WAIT_TIME = 20 

def send_whatsapp_messages():
    if not numbers:
        print("No numbers to process. Exiting.")
        return

    print(f"Launching Chrome... Found {len(numbers)} numbers in file.")
    
    options = Options()
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    driver.get("https://web.whatsapp.com")
    print("\n--- ACTION REQUIRED ---")
    print("If you see a QR code, scan it now. The script will start once you are logged in.")

    # Loop through the numbers loaded from the file
    for index, phone in enumerate(numbers):
        try:
            # 1. Open the specific chat URL
            url = f"https://web.whatsapp.com/send?phone={phone}&text={message}"
            driver.get(url)

            # 2. Wait for the message box to be visible
            message_box_xpath = '//div[@contenteditable="true"][@data-tab="10"]'
            
            wait = WebDriverWait(driver, WAIT_TIME)
            message_box = wait.until(EC.presence_of_element_located((By.XPATH, message_box_xpath)))

            # 3. FIX: Press ENTER to actually send the message
            time.sleep(2) 
            message_box.send_keys(Keys.ENTER)
            
            # 4. Final verification buffer
            time.sleep(3) 
            
            print(f"[{index + 1}/{len(numbers)}] ✅ Sent to: {phone}")

        except Exception as e:
            print(f"[{index + 1}/{len(numbers)}] ❌ Failed: {phone} (Check if number is valid or page loaded slow)")

    print("\nAll tasks completed. Closing browser in 5 seconds...")
    time.sleep(5)
    driver.quit()

if __name__ == "__main__":
    send_whatsapp_messages()