import cv2
import pytesseract
from PIL import Image


# If Tesseract is not detected automatically, uncomment this line
# and update the path if needed.

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_from_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return "Error: Unable to read image."

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    threshold = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    text = pytesseract.image_to_string(threshold)

    if text.strip() == "":
        return "No readable text found in the image."

    return text.strip()