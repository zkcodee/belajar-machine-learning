import pandas as pd
import re
import pickle
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC

try:
    stopwords.words("indonesian")
except LookupError:
    nltk.download("stopwords")

STOP_WORDS_ID = set(stopwords.words("indonesian"))

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text) # hapus karakter non-alfanumerik
    text = re.sub(r"\d+", "", text) # hapus angka
    text = text.strip() # hapus spasi di awal dan akhir
    tokens = text.split()
    filtered_tokens = [word for word in tokens if word not in STOP_WORDS_ID]
    return " ".join(filtered_tokens)


try:
    df = pd.read_csv("dataset.csv")
    print("Dataset 'dataset.csv' berhasil dimuat.")
    print("\n## Ringkasan Jumlah Data per Kategori ##")
    counts = df['label'].value_counts()

    for label_value, count in counts.items():
        label_name = "Penipuan" if label_value == 1 else "Bukan Penipuan"
        print(f"Jumlah data {label_name}: {count} baris")

    total = counts.sum()

    print(f"Total jumlah data: {total} baris")
    print("----------------------------------------")
except FileNotFoundError:
    print("Error: File 'dataset.csv' tidak ditemukan.")
    exit()

print("Membersihkan data teks...")
df["cleaned_text"] = df["teks"].apply(preprocess_text)

vectorizer = TfidfVectorizer(lowercase=False, ngram_range=(1, 2), min_df=2, max_df=0.95)
text_features = vectorizer.fit_transform(df["cleaned_text"])


y = df["label"]

print("Melatih model dengan fitur gabungan...")
model = SVC(kernel="linear", probability=True)
model.fit(text_features, y)
print("Model berhasil dilatih.")

final_object = {
    "model": model,
    "vectorizer": vectorizer,
}

filename = "model.pkl"
with open(filename, "wb") as file:
    pickle.dump(final_object, file)

print(f"\nProses selesai! Model baru telah disimpan ke dalam file '{filename}'.")
