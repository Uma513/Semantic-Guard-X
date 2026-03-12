# Semantic-Guard-X: Shadow-Text Phishing Detection

Semantic-Guard-X is a simple cybersecurity tool that detects modern phishing techniques by analyzing HTML content.

## Features

- Detects Unicode homoglyph attacks (fake characters that look like normal letters)
- Detects hidden phishing keywords using CSS (display:none or visibility:hidden)
- Scans HTML pages to identify possible phishing behavior

## Project Structure

Semantic-Guard-X
│
├── Scanner.py
├── requirements.txt
├── README.md
└── test_cases
      normal_page.html
      phishing_page.html

## How to Run

1. Install requirements

pip install -r requirements.txt

2. Run the scanner

python Scanner.py

## Output

The scanner analyzes HTML files and reports:

SAFE PAGE → No suspicious behavior detected  
HIGH RISK → Possible phishing techniques detected