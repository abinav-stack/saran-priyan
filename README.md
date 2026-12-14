# Crop Yield Advisory Assistant 🌾

## Project Description
The Crop Yield Advisory Assistant is an AI-powered application that analyzes farm data and provides useful agricultural advisories. It uses Python, Streamlit, Pandas, and Groq AI.

## Features
- Upload crop yield CSV files.
- Preview and validate farm data.
- Calculate average crop yield.
- Compare district-wise crop yields.
- Identify farms with yield below 80% of their district average.
- Generate AI-powered agricultural advisories.
- Provide advisories in English, Tamil, and Hindi.
- Suggest questions to ask farmers.

## Technologies Used
- Python
- Streamlit
- Pandas
- Groq AI

## Project Structure
- `app.py` – Main application.
- `generate_data.py` – Generates sample farm data.
- `data/` – Contains CSV datasets.
- `prompts/` – Contains AI prompt instructions.
- `requirements.txt` – Required Python packages.
- `.env.example` – Example environment configuration.

## Installation and Execution

1. Install Python 3.11.
2. Install the required packages:

   `pip install -r requirements.txt`

3. Configure your Groq API key in `.streamlit/secrets.toml`.

4. Run the application:

   `python -m streamlit run app.py`

## Important Note
This application provides data-based advisory information only. It does not replace professional agricultural advice.
