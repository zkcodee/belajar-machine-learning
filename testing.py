import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

st.set_page_config(page_title="Verifido -  Validasi pesanmu")

data = pd.read_csv('dataset.csv')
X = data['teks']
y = data['label']

@st.cache_resource
def latih_model():
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.25, random_state=42)
    
    pipeline = Pipeline([
        ('vectorizer', TfidfVectorizer(min_df=2, max_df=0.95)),
        ('classifier', SVC(kernel='linear'))
    ])
    
    pipeline.fit(X_train, y_train)
    
    predictions = pipeline.predict(X_test)
    return pipeline, X_test, y_test, predictions

model, X_test, y_test, predictions = latih_model()


st.header("Hasil Pengujian Model")

st.subheader("📊 Laporan Klasifikasi (Precision, Recall, F1)")
report_dict = classification_report(y_test, predictions, output_dict=True)
report_df = pd.DataFrame(report_dict).transpose()
st.dataframe(report_df, use_container_width=True)

st.subheader("📈 Confusion Matrix")
cm = confusion_matrix(y_test, predictions, labels=model.classes_)
fig, ax = plt.subplots()
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=model.classes_)
disp.plot(ax=ax, cmap='Blues')
st.pyplot(fig)