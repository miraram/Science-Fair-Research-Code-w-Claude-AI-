from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

print("Setting up driver...")
service = Service(ChromeDriverManager().install())
print("Opening Chrome...")
driver = webdriver.Chrome(service=service)
print("Navigating to SwissDock...")
driver.get("https://www.swissdock.ch/")
input("Press Enter to close...")
driver.quit()