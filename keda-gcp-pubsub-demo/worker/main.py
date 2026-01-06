import os
import time
from google.cloud import pubsub_v1

PROJECT_ID = os.environ["GCP_PROJECT"]
SUBSCRIPTION_ID = os.environ["SUBSCRIPTION_ID"]
PROCESS_TIME = int(os.environ.get("PROCESS_TIME", "2"))

subscriber = pubsub_v1.SubscriberClient()
subscription_path = subscriber.subscription_path(
    PROJECT_ID,
    SUBSCRIPTION_ID
)

def callback(message):
    print(f"Processing message: {message.data}")
    time.sleep(PROCESS_TIME)
    message.ack()

print("Worker started, waiting for messages...")
subscriber.subscribe(subscription_path, callback=callback)

while True:
    time.sleep(60)

