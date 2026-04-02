from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

def get_driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox") # Needed for container
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    service = Service("/usr/bin/chromedriver")    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def scrape_website(website):
    driver = get_driver()
    try:
        driver.get(website)
        driver.implicitly_wait(10)
        html = driver.page_source
        return html
    finally:
        driver.quit()