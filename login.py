from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from dotenv import load_dotenv
import os

url = "https://instagram.com"

driver = webdriver.Chrome()

load_dotenv()
username = os.getenv("INSTAGRAM_USERNAME")
password = os.getenv("INSTAGRAM_PASSWORD")

if not username or not password:
    raise ValueError("Файл .env не полный")

try:
    driver.get(url = url)
    time.sleep(2)
    driver.find_element(By.NAME, "username").send_keys(username)
    time.sleep(1)
    driver.find_element(By.NAME, "password").send_keys(password, Keys.RETURN)
    print("Успешный вход")
    time.sleep(10)
except Exception as ex:
    print(ex)
finally:
    driver.quit()

