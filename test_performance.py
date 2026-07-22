from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    # وقت الانتظار العشوائي بين كل طلب وآخر (من ثانية إلى 3 ثوانٍ)
    wait_time = between(1, 3)

    @task
    def check_login_page(self):
        # محاكاة زيارة صفحة تسجيل الدخول لقياس زمن الاستجابة
        self.client.get("/practice-test-login/")
        from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def check_login_page(self):
        # إضافة هوية متصفح حقيقي (User-Agent) لتفادي الحظر
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        self.client.get("/practice-test-login/", headers=headers)