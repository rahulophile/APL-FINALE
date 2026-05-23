#!/bin/bash
set -e

echo "Deploying CrowdShield AI to GCP Cloud Run..."

if ! command -v gcloud &> /dev/null
then
    echo "gcloud could not be found. Please install the Google Cloud SDK."
    exit 1
fi

# 1. Deploy Backend to Cloud Run
echo "Deploying API to Cloud Run..."
gcloud run deploy crowdshield-api \
    --source ./backend \
    --region us-central1 \
    --allow-unauthenticated \
    --set-env-vars "GOOGLE_GENAI_API_KEY=${GEMINI_API_KEY},FERNET_KEY=${FERNET_KEY}"

# Extract the backend URL dynamically
BACKEND_URL=$(gcloud run services describe crowdshield-api --region us-central1 --format 'value(status.url)')
echo "API deployed at: $BACKEND_URL"

# 2. Deploy Frontend to Cloud Run
echo "Deploying Frontend to Cloud Run..."
gcloud run deploy crowdshield-web \
    --source ./frontend \
    --region us-central1 \
    --allow-unauthenticated \
    --set-env-vars "NEXT_PUBLIC_API_URL=${BACKEND_URL}/api"

echo "✅ CrowdShield AI fully deployed successfully!"
