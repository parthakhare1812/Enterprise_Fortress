from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    # Wait 1-5 seconds between tasks (simulating thinking time)
    wait_time = between(1, 5)

    @task(3) # Weight: 3 (Users do this 3x more often)
    def view_items(self):
        self.client.get("/api/items")

    @task(1) # Weight: 1
    def checkout(self):
        # Simulate a POST request with JSON
        self.client.post("/api/checkout", json={"id": 1, "qty": 1})

    def on_start(self):
        # Runs when a user is spawned (e.g., Login)
        self.client.post("/login", json={"user": "test", "pass": "123"})