import os
import re

data_dir = "data/contracts/"
processed_dir = "data/processed/"

os.makedirs(processed_dir, exist_ok=True)

def clean_text(text):
    text = re.sub(r'\n+', '\n', text)       # remove multiple newlines
    text = re.sub(r'\s+', ' ', text)        # collapse whitespace
    return text.strip()

for filename in os.listdir(data_dir):
    if filename.endswith(".txt"):
        with open(os.path.join(data_dir, filename), 'r', encoding='utf-8') as f:
            text = f.read()
        cleaned = clean_text(text)
        with open(os.path.join(processed_dir, filename), 'w', encoding='utf-8') as f:
            f.write(cleaned)

print("All documents cleaned and saved in 'data/processed/'")
