AI TEXT SUMMARIZER - GROQ API

PROJECT FILES
- app.py          Main Streamlit application
- requirements.txt Python package dependencies
- .env            Groq API key configuration

SETUP
1. Install Python 3.10 or newer.
2. Open a terminal inside this project folder.
3. Install packages:
   pip install -r requirements.txt
4. Open the .env file and replace:
   GROQ_API_KEY=your_groq_api_key_here
   with your actual Groq API key.
5. Run the application:
   streamlit run app.py
6. Open the local URL shown in the terminal (usually http://localhost:8501).

GET A GROQ API KEY
Visit https://console.groq.com/ and create an API key.
Keep your API key private. Do not upload your real .env file to GitHub.

FEATURES
- Paste text or upload a .txt file
- Simple, bullet-point, detailed, or short summary
- English, Tamil, and Tanglish output
- Download the generated summary as a text file
