import os
from fastapi import FastAPI
from google.cloud import pubsub_v1

PROJECT_ID = os.environ["GCP_PROJECT"]
TOPIC_ID = os.environ["TOPIC_ID"]

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

app = FastAPI(title="KEDA GCP Pub/Sub Demo API")

@app.post("/enqueue")
def enqueue(jobs: int = 10):
    for i in range(jobs):
        publisher.publish(
            topic_path,
            f"job-{i}".encode("utf-8")
        )

    return {
        "status": "ok",
        "jobs_published": jobs
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

