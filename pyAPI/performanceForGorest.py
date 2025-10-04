import subprocess
from locust import HttpUser, task, between

class GroceryStoreAPITest(HttpUser):
    wait_time = between(1, 3)


    @task(2)
    def goRest1(self):
        self.client.get("/public/v2/posts", headers=self.headers)

    @task(1)
    def goRest3(self):
        self.client.get("/public/v2/todos", headers=self.headers)

# Hàm chạy Locust thông qua subprocess


