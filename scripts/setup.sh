#!/bin/bash
echo "DRISHTI v5.3 SARVATRA Setup"
cp .env.example .env
echo ".env created — add your API keys!"
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
docker-compose up neo4j postgres redis -d
sleep 10
echo "Done! Run: uvicorn backend.main:app --reload"
echo "Frontend: cd frontend && npm install && npm run dev"
