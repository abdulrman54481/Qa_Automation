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
driver.find_element(By.ID, "password").send_keys("Password1283")
time.sleep(1)

# 5. الضغط على زر Submit تلقائياً
driver.find_element(By.ID, "submit").click()

# 6. الانتظار 5 ثوانٍ لمشاهدة النتيجة
# الانتظار لمشاهدة النتيجة
time.sleep(2)

# التقاط نص رسالة الخطأ وطباعته
error_text = driver.find_element(By.ID, "error").text
print("Error text is:", error_text)

# التقييم التلقائي للاختبار (نجاح أم فشل)
if "invalid" in error_text:
    print("TEST PASSED: System rejected the wrong password!")
else:
    print("TEST FAILED: Unexpected system behavior.")

# إغلاق المتصفح تلقائياً
driver.quit()