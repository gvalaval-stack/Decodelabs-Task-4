# Image Text Recognition using Tesseract OCR

## Overview
This project demonstrates a basic Optical Character Recognition (OCR) task using the pre-trained **Tesseract OCR** engine through the **pytesseract** library in Python.

The program extracts printed text from an image, calculates the average confidence score of the recognized words, measures the recognition time, and displays the results.

---

## Objective
Implement a basic image/text recognition task using a pre-trained model and display the recognized output clearly.

---

## Features
- Extracts text from an image
- Uses the pre-trained Tesseract OCR engine
- Counts the number of detected words
- Calculates the average confidence score
- Measures OCR execution time
- Displays recognition results in the console

---

## Technologies Used
- Python 3.x
- Pillow (PIL)
- pytesseract
- Tesseract OCR Engine

---

## Project Structure

```
Image-Text-Recognition/
│
├── ocr_sample.png        # Sample input image
├── ocr.py                # OCR program
├── README.md             # Project documentation
```

---

## Installation

### 1. Install Python Libraries

```bash
pip install pillow pytesseract
```

### 2. Install Tesseract OCR

Download and install Tesseract OCR for your operating system.

**Windows**
https://github.com/UB-Mannheim/tesseract/wiki

After installation, specify its location in Python if needed:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

---

## How to Run

Place your input image (`ocr_sample.png`) in the project folder.

Run:

```bash
python ocr.py
```

---

## Sample Input

Image containing the text:

```
DecodeLabs AI Internship
Geeshma Laxmi - 2023001416
```

---

## Sample Output

```
>>> Output

Recognized Text:
DecodeLabs AI Internship
Geeshma Laxmi - 2023001416

Words detected: 7
Average confidence: 92.3%
Recognition time: 540.2 ms
```

---

## Approach

1. Load the input image using Pillow.
2. Record the start time.
3. Extract text using Tesseract OCR (`image_to_string()`).
4. Retrieve confidence scores using `image_to_data()`.
5. Calculate the average confidence.
6. Count the detected words.
7. Measure execution time.
8. Display the OCR results.

---

## Libraries Used

### Pillow
Used to load and process the input image.

### pytesseract
Python wrapper for the Tesseract OCR engine.

### time
Used to measure OCR execution time.

---

## Results

- Successfully recognized printed text from the input image.
- Average OCR confidence: **92.3%**
- Recognition time: **540.2 ms**
- Correctly detected **7 words**.

---

## Applications

- Document digitization
- ID card and certificate scanning
- Receipt and invoice processing
- Automatic form reading
- Text extraction from images

---

## Future Improvements

- Support handwritten text recognition
- Process multiple images at once
- Build a graphical user interface (GUI)
- Add image preprocessing for better OCR accuracy
- Export recognized text to PDF or Word

---

## Author

**Geeshma Laxmi**

AI Internship Project – Basic Image/Text Recognition using Tesseract OCR
