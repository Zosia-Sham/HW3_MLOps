from locust import HttpUser, task, between

class MyUser(HttpUser):
    host = "http://localhost:8000"
    wait_time = between(0.1, 1)

    @task(3)
    def get_random(self):
        self.client.get("/random/number")

    @task(2)
    def get_text(self):
        self.client.get("/random/text")

    @task(5)
    def predict(self):
        self.client.post("/predict")
        
