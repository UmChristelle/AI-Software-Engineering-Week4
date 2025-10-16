from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import os

def run_login_test(url, username, password, headless=True):
    opts = Options()
    if headless:
        opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)
    try:
        driver.get(url)

        # wait for username input
        WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.NAME, "username")))

        driver.find_element(By.NAME, "username").send_keys(username)
        driver.find_element(By.NAME, "password").send_keys(password)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        # wait for either logout or error
        success = False
        try:
            WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "logout")))
            success = True
        except:
            try:
                driver.find_element(By.CLASS_NAME, "error")
                success = False
            except:
                success = False

        # ensure screenshot folder exists
        os.makedirs("report/screenshots", exist_ok=True)
        screenshot_name = f"report/screenshots/login_{username}_{'success' if success else 'fail'}.png"
        driver.save_screenshot(screenshot_name)

    finally:
        driver.quit()
    return success

if __name__ == "__main__":
    url = "http://localhost:8000/login.html"



    # Now we skip server check for local file
    # if not wait_for_server(url):
    #     exit(1)

    results = []
    tests = [
        ("valid_user", "valid_pass"),
        ("invalid_user", "wrong_pass"),
    ]

    for u, p in tests:
        ok = run_login_test(url, u, p)
        results.append((u, ok))

    matched = sum(1 for r in results if (r[0] == "valid_user" and r[1]) or (r[0] != "valid_user" and not r[1]))
    total = len(results)
    print("Results:", results)
    print(f"Matched {matched}/{total} = {matched / total * 100:.1f}%")
