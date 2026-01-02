import fitz  # PyMuPDF

def extract_images_from_pdf(pdf_path):
    # Open the PDF file
    pdf_document = fitz.open(pdf_path)

    image_paths = []

    # Loop through each page
    for page_number in range(len(pdf_document)):
        page = pdf_document[page_number]

        # Get images from the page
        images = page.get_images(full=True)

        # Loop through images on the page
        for image_index, image in enumerate(images):
            xref = image[0]

            # Extract image bytes
            base_image = pdf_document.extract_image(xref)
            image_bytes = base_image["image"]

            # Save image to uploads folder
            image_path = f"uploads/page{page_number}_img{image_index}.png"
            with open(image_path, "wb") as image_file:
                image_file.write(image_bytes)

            image_paths.append(image_path)

    return image_paths
