# 📖 Pali Dictionary Web App

A lightweight Flask app that extracts Devanagari words from XML files and displays them in a searchable dictionary using a PostgreSQL backend (Railway-hosted).

## 🔧 Stack

- Python 3.11+
- Flask (UI & API)
- PostgreSQL (via Railway)
- lxml + regex (Devanagari XML parsing)
- dotenv (for env configs)

## ✅ Features

- Parse & insert unique Devanagari words from XML
- Store in PostgreSQL (with deduplication)
- Display in browser (/dictionary)
- Translate via simple UI (/)

## 🛠️ Setup

```bash
git clone https://github.com/yourname/pali-dictionary.git
cd pali-dictionary
pip install -r requirements.txt

# Create .env file with DB config
touch .env
# Add: DB_NAME=... etc

# Insert XML words
python scripts/parse_insert.py

# Run Flask server
python app.py
