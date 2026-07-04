# Merchant Engagement Assistant

## Overview

A FastAPI based merchant assistant that generates contextual messages using merchant, category and trigger data.

## Features

- Context storage
- Trigger based message generation
- Merchant recommendations
- Conversation replies
- Health monitoring endpoint

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic

## Deployment

Run locally:

uvicorn app:app --host 0.0.0.0 --port 8080

Deploy using Render with:

Build Command:
pip install -r requirements.txt

Start Command:
uvicorn app:app --host 0.0.0.0 --port $PORT