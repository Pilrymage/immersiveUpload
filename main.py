import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.options import Options
from selenium.common.exceptions import TimeoutException


# Firefox 使用默认profile，
options = Options()
profile_path = r'C:\Users\pilrymage\AppData\Roaming\Mozilla\Firefox\Profiles\lxi6enbz.default-esr-1'
options.add_argument("-profile")
options.add_argument(profile_path)


WEB_APP_URL = "https://app.immersivetranslate.com/subtitle"
UPLOADS_DIR = "uploads" 
os.makedirs(UPLOADS_DIR, exist_ok=True)

driver = webdriver.Firefox(options=options)
wait = WebDriverWait(driver, 300)

try:
    files_to_process = os.listdir(UPLOADS_DIR)
    if not files_to_process:
        print(f"文件夹 '{UPLOADS_DIR}' 中没有找到任何文件，程序退出。")
    else:
        print(f"找到 {len(files_to_process)} 个文件，准备开始批量处理: {files_to_process}")
    
    for filename in files_to_process:
        try:
            full_file_path = os.path.abspath(os.path.join(UPLOADS_DIR, filename))
            print(f"\n--- 正在处理文件: {filename} ---")

            driver.get(WEB_APP_URL)
            file_input = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input")) # <--- 修改这里的选择器
            )
            file_input.send_keys(full_file_path)
            print(f"文件 '{full_file_path}' 已成功发送至上传组件。")

            status_element_selector = (By.CSS_SELECTOR, "div.flex:nth-child(1) > span:nth-child(1)")
            completion_text = "已完成翻译 ✅"
            wait.until(
                EC.text_to_be_present_in_element(status_element_selector, completion_text) # <--- 修改这里的选择器
            )
            time.sleep(5)

        except TimeoutException:
            print(f"失败: 文件 '{filename}' 处理超时。在规定时间内未等到完成信号。")
        except Exception as e:
            print(f"失败: 文件 '{filename}' 处理时发生未知错误: {e}")

except Exception as e:
    print(f"发生错误: {e}")

finally:
    # --- 7. 清理 ---
    print("\n所有文件处理完毕，将在10秒后关闭浏览器...")
    time.sleep(10)
    driver.quit()