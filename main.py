from PIL import Image
import pytesseract
import time

# Load image
img = Image.open("ocr_sample.png")

# Start timer
start = time.time()

# Extract text
text = pytesseract.image_to_string(img)

# Stop timer
elapsed = time.time() - start

# Get confidence scores
data = pytesseract.image_to_data(
    img,
    output_type=pytesseract.Output.DICT
)

# Store valid confidence values
confidences = [
    int(c) for c in data["conf"]
    if c != "-1"
]

# Calculate average confidence
avg_conf = sum(confidences) / len(confidences)

# Count detected words
word_count = len(text.split())

# Display results
print(">>> Output")
print("Recognized Text:")
print(text)

print(f"\nWords detected: {word_count}")
print(f"Average confidence: {avg_conf:.1f}%")
print(f"Recognition time: {elapsed * 1000:.1f} ms")
