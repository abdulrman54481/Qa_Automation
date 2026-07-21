from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. فتح متصفح كروم تلقائياً
driver = webdriver.Chrome()

# 2. التوجه إلى موقع اختبار تسجيل الدخول
driver.get("https://practicetestautomation.com/practice-test-login/")
driver.maximize_window()
time.sleep(2)

# 3. إدخال اسم المستخدم تلقائياً
driver.find_element(By.ID, "username").send_keys("student")

# 4. إدخال كلمة المرور تلقائياً
driver.find_element(By.ID, "password").send_keys("Password123")
time.sleep(1)

# 5. الضغط على زر Submit تلقائياً
driver.find_element(By.ID, "submit").click()

# 6. الانتظار 5 ثوانٍ لمشاهدة النتيجة
time.sleep(5)

# 7. إغلاق المتصفح تلقائياً
driver.quit()