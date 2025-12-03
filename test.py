from selenium import webdriver
import time

def setup_driver():
    """讓 Selenium Manager 自動尋找和啟動驅動程式"""
    print("嘗試啟動 Chrome 瀏覽器...")
    try:
        # 只要直接呼叫 webdriver.Chrome()
        # Selenium Manager 會自動檢查您的 Chrome 版本 (142.x.x.x)
        # 並自動下載和配置對應的 ChromeDriver 
        driver = webdriver.Chrome() 
        driver.maximize_window()
        print("✅ 瀏覽器已成功啟動！(由 Selenium Manager 自動處理驅動程式)")
        return driver
    except Exception as e:
        print("❌ 啟動驅動程式時發生錯誤！")
        print(f"錯誤訊息：{e}")
        print("\n請檢查：1. Selenium 是否已更新到最新版本。 2. 您的 Chrome 瀏覽器是否是最新的。")
        return None

def open_website(driver):
    """打開 Google 網站並關閉"""
    if driver:
        url = "https://www.google.com" 
        driver.get(url)
        print(f"已導航至：{url}")
        
        # 讓瀏覽器停留 5 秒
        time.sleep(5)
        
        driver.quit()
        print("瀏覽器已關閉。")

if __name__ == "__main__":
    driver = setup_driver()
    if driver:
        open_website(driver)