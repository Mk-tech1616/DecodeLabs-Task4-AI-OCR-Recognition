# 🔍 AI OCR Text Recognition System

## 📌 Project Overview

This project was developed as **Project 4** during my **Artificial Intelligence Internship at Decode Labs**.

The application is an **AI-powered OCR (Optical Character Recognition) System** that extracts text from uploaded images using **Tesseract OCR** and **OpenCV**. It provides a simple web interface where users can upload an image, preview it, extract text, and copy or download the recognized text.

---

# 🎯 Objective

The objective of this project is to demonstrate how Artificial Intelligence can recognize and extract text from images using OCR technology.

---

# 🚀 Features

- 📤 Upload Image
- 🖼️ Image Preview
- 🔍 OCR Text Extraction
- 📋 Copy Extracted Text
- ⬇️ Download Extracted Text (.txt)
- 🌙 Dark / Light Mode
- 📱 Responsive User Interface
- ⚡ Fast Processing using Flask
- 📚 About OCR Section
- ⚙️ How It Works Section

---

# 🛠 Technologies Used

- Python 3
- Flask
- OpenCV
- Tesseract OCR
- pytesseract
- Pillow
- HTML5
- CSS3
- JavaScript

---

# 🤖 AI Technique Used

## Optical Character Recognition (OCR)

OCR (Optical Character Recognition) is an Artificial Intelligence technology that converts printed or handwritten text in images into machine-readable text.

This project uses:

- **OpenCV** for image preprocessing
- **Tesseract OCR Engine** for text recognition
- **Flask** as the backend web framework

---

# 📁 Project Structure

```text
DecodeLabs-Task4-AI-OCR-Recognition/
│
├── app.py
├── ocr.py
├── requirements.txt
├── README.md
│
├── uploads/
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── Screenshots/
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/Mk-tech1616/DecodeLabs-Task4-AI-OCR-Recognition.git
```

## Go to Project Folder

```bash
cd DecodeLabs-Task4-AI-OCR-Recognition
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Install Tesseract OCR

Download and install Tesseract OCR for Windows:

https://github.com/UB-Mannheim/tesseract/wiki

After installation, ensure the following path is configured in `ocr.py`:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

---

## Run the Project

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

# 🧪 Sample Input

Upload an image containing text such as:

```
Hello World

Welcome to AI OCR Project
```

---

# ✅ Sample Output

```
Hello World

Welcome to AI OCR Project
```

*Note:* OCR accuracy depends on image quality, font style, font size, and background. Minor recognition differences may occur.

---

# 🔄 Workflow

1. User uploads an image.
2. Image is preprocessed using OpenCV.
3. Tesseract OCR extracts text from the image.
4. Extracted text is displayed on the webpage.
5. User can copy or download the recognized text.

---

# 📊 Learning Outcomes

Through this project, I learned:

- Optical Character Recognition (OCR)
- OpenCV Image Processing
- Tesseract OCR Integration
- Flask Web Development
- File Upload Handling
- HTML, CSS & JavaScript
- Responsive UI Design
- Git & GitHub

---

# 📷 Screenshots

The project includes screenshots demonstrating:

- Home Page
- Image Upload
- OCR Result
- Dark Mode
- Responsive Layout

---

# 👨‍💻 Developer

**Manoj Kumar R**

Artificial Intelligence Intern

Decode Labs

2026

---

# 📄 License

This project was developed for educational purposes as part of the **Decode Labs Artificial Intelligence Internship Program**.
