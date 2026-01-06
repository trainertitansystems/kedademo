# KEDA GCP Pub/Sub Demo

Event-driven autoscaling on GKE using KEDA and GCP Pub/Sub.

## Components
- API: Publishes messages
- Worker: Consumes messages (scaled by KEDA)
- KEDA: Scales workers based on Pub/Sub backlog

## Demo Flow
1. Enqueue jobs
2. Observe worker scale-up
3. Observe scale-to-zero


