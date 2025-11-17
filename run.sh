#!/bin/bash

echo "Starting Voice to Image Generator..."
echo "Make sure you have set GOOGLE_API_KEY in .env file"
echo ""

if [ ! -f .env ]; then
    echo "Error: .env file not found!"
    echo "Please copy .env.example to .env and add your API key"
    exit 1
fi

streamlit run app.py
