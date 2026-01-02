from fastapi import FastAPI, UploadFile, File
import shutil
import os

from pdf_utils import extract_images_from_pdf
from ocr import extract_text_from_image
from extractor import extract_information

# Create FastAPI app
app = FastAPI()

# Create uploads folder if not exists
os.makedirs("uploads", exist_ok=True)

@app.post("/extract-info/")
async def extract_info(pdf: UploadFile = File(...)):
    # Save uploaded PDF
    pdf_path = f"uploads/{pdf.filename}"
    with open(pdf_path, "wb") as buffer:
        shutil.copyfileobj(pdf.file, buffer)

    # Step 1: Extract images from PDF
    image_paths = extract_images_from_pdf(pdf_path)

    # Step 2: OCR on each image
    full_text = ""
    for image_path in image_paths:
        full_text += extract_text_from_image(image_path) + " "

    # Step 3: Extract information from text
    extracted_data = extract_information(full_text)

    return extracted_data
