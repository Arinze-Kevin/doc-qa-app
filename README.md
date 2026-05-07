# 🧠 DocMind AI

A professional document question-answering application powered by OpenAI.
Upload any `.txt` or `.pdf` file and ask questions about its content in
plain English. DocMind returns precise, context-aware answers instantly.

---

## Features

- Upload `.txt` and `.pdf` documents
- Ask natural language questions about any document
- Powered by OpenAI GPT-4o Mini
- Clean, professional dark-themed UI
- Fast and accurate responses

---

## Project Structure

    doc-qa-app/
    │
    ├── app.py                  # Application entry point
    ├── config.py               # Centralised app and model configuration
    ├── .env                    # Secret keys (never committed to Git)
    ├── .env.example            # Environment variable template
    ├── .gitignore              # Git ignore rules
    ├── requirements.txt        # Project dependencies
    ├── README.md               # Project documentation
    │
    ├── assets/
    │   └── styles.css          # Global stylesheet
    │
    ├── components/
    │   ├── __init__.py
    │   └── uploader.py         # File upload UI component
    │
    ├── services/
    │   ├── __init__.py
    │   └── qa_service.py       # OpenAI API integration
    │
    └── utils/
        ├── __init__.py
        └── file_handler.py     # File reading and text extraction

---

## Getting Started

**1. Clone the repository**

    git clone https://github.com/yourusername/doc-qa-app.git
    cd doc-qa-app

**2. Install dependencies**

    pip install -r requirements.txt

**3. Configure environment variables**

    cp .env.example .env

Open `.env` and replace the placeholder with your actual OpenAI API key.

**4. Run the application**

    streamlit run app.py

---

## Requirements

- Python 3.10 or higher
- OpenAI API key — get one at [platform.openai.com](https://platform.openai.com)

---

## Tech Stack

- [Streamlit](https://streamlit.io) — UI framework
- [OpenAI API](https://platform.openai.com) — Language model
- [pdfplumber](https://github.com/jsvine/pdfplumber) — PDF text extraction
- [python-dotenv](https://github.com/theskumar/python-dotenv) — Environment variable management