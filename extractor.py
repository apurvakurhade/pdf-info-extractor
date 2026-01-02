import spacy
import re

# Load spaCy English NLP model
nlp = spacy.load("en_core_web_sm")

def extract_information(text):
    # Run NLP on text
    doc = nlp(text)

    # Dictionary to store extracted data
    extracted_data = {
        "PERSON": set(),
        "ORG": set(),
        "DATE": set(),
        "LOCATION": set(),
        "EMAIL": set(),
        "PHONE": set(),
        "MONEY": set()
    }

    # Extract named entities using spaCy
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            extracted_data["PERSON"].add(ent.text)

        elif ent.label_ == "ORG":
            extracted_data["ORG"].add(ent.text)

        elif ent.label_ == "DATE":
            extracted_data["DATE"].add(ent.text)

        elif ent.label_ == "GPE":
            extracted_data["LOCATION"].add(ent.text)

    # Extract emails using regex
    emails = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    extracted_data["EMAIL"].update(emails)

    # Extract phone numbers (10-digit)
    phones = re.findall(r"\b\d{10}\b", text)
    extracted_data["PHONE"].update(phones)

    # Extract money values
    money = re.findall(r"(₹|\$|Rs\.?)\s?\d+(?:,\d+)*(?:\.\d+)?", text)
    extracted_data["MONEY"].update(money)

    # Convert sets to lists for JSON response
    return {key: list(value) for key, value in extracted_data.items()}
