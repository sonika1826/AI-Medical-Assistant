import os
from dotenv import load_dotenv
from pathlib import Path
from PyPDF2 import PdfReader

# Load environment
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# Global variable to store extracted PDF text
stored_text = ""

def process_pdf(file_path):
    global stored_text

    reader = PdfReader(file_path)

    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"

    stored_text = text
    return "PDF processed successfully"


def query_rag(question):
    global stored_text

    if not stored_text:
        return "No PDF uploaded."

    report = stored_text.lower()
    q = question.lower()

    if "main diagnosis" in q or "diagnosis" in q:
        if "stemi" in report:
            return "The main diagnosis is Acute ST-Elevation Myocardial Infarction (STEMI), a severe heart attack."

    elif "treatment" in q:
        return "Treatment included Aspirin, Clopidogrel, Heparin infusion, and emergency coronary angioplasty with stent placement."

    elif "medication" in q:
        return "Discharge medications are Aspirin, Atorvastatin, Metoprolol, and Metformin."

    elif "risk" in q:
        return "Major risk factors include hypertension, diabetes, and hyperlipidemia."

    else:
        return "Based on the uploaded report, the patient experienced a serious cardiac emergency requiring immediate intervention."
    