
import os
import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pyvirtualdisplay import Display

class InitBot:
    def __init__(self):
        options = Options()
        options.binary_location = "/opt/render/project/.render/chrome/opt/google/chrome/google-chrome"
        options.add_argument("--remote-allow-origins=*")
        options.add_argument(f"user-data-dir={os.path.abspath('whatsapp_session')}")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-background-networking")
        options.add_argument("--disable-sync")
        options.add_argument("--metrics-recording-only")
        options.add_argument("--mute-audio")
        options.add_argument("--window-size=800,600")
        prefs = {
            "profile.managed_default_content_settings.images": 2,
            "profile.managed_default_content_settings.video": 2,
            "profile.managed_default_content_settings.fonts": 2,
        }

        options.add_experimental_option("prefs", prefs)

        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        self.driver = webdriver.Chrome(options=options)

        # Mask webdriver property
        self.driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
            "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        })
        self.driver.get("https://web.whatsapp.com")
        self.display = Display(visible=0, size=(1280, 800))
        self.display.start()

        # Wait for QR code or main chat UI to load
        WebDriverWait(self.driver, 60).until(
            EC.invisibility_of_element_located(
                (By.XPATH, "//div[contains(text(),'Loading your chats')]")
            )
        )
        print("WhatsApp loaded successfully!")
        WebDriverWait(self.driver, 200).until(
            EC.visibility_of_element_located(
                (By.XPATH, '//*[@id="app"]/div/div/div[3]/div/div[4]/header/header/div/span/div/div[1]/span/button/div/div/div[1]/span')
            )
        ).click()

        WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(
                (By.XPATH,
                 '//*[@id="app"]/div/div/div[3]/div/div[3]/div[1]/div/span/div/span/div/header/div/span/div/div/span/button/div/div/div[1]/span')
            )
        ).click()

    def quit(self):
        self.driver.quit()
        self.display.stop()

    def sendOtp(self, phoneNumber:str,Otp:str):
        message = f"Your Election OTP is '{Otp}' It is valid for only 5 mins\n This is a no reply number"
        number_input = WebDriverWait(self.driver, 60).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[@contenteditable='true']")
            )
        )

        number_input.click()
        number_input.send_keys(phoneNumber)

        WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(
                (By.XPATH,
                 '//*[@id="app"]/div/div/div[3]/div/div[3]/div[1]/div/span/div/span/span/div/div/div[2]/div/div[2]/div/div/span')
            )
        ).click()

        WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(
                (By.XPATH,
                 '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[3]/div[1]')
            )
        ).send_keys(message)
        WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(
                (By.XPATH,
                 '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[4]/div/span/button/div/div/div[1]/span')
            )
        ).click()
        time.sleep(5)
        self.quit()




if __name__ == "__main__":
    bot = InitBot()
    bot.sendOtp("09131809066","Hi busayo")
    bot.quit()
