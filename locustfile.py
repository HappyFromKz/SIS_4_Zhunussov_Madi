"""
locustfile.py - workload model for SIS 4.

Mix (assumed - I have no analytics for this toy service):
  60% list items, 30% view one item, 10% search
Think time: 0.5-1.5 s (mean 1.0 s), like a person clicking through a catalogue.
"""
import random
from locust import HttpUser, between, task


class CatalogueUser(HttpUser):
    wait_time = between(0.5, 1.5)

    @task(6)
    def list_items(self):
        self.client.get("/items", name="GET /items")

    @task(3)
    def view_item(self):
        self.client.get(f"/items/{random.randint(1, 1000)}", name="GET /items/[id]")

    @task(1)
    def search(self):
        self.client.get("/search?q=hammer", name="GET /search")
