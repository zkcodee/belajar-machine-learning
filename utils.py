import pickle
from pydoc import text
import random
import re
import requests
import nltk
from nltk.corpus import stopwords
from urllib.parse import urlparse

import constants

try:
    stopwords.words("indonesian")
except LookupError:
    nltk.download("stopwords")

STOP_WORDS_ID = set(stopwords.words("indonesian"))
PHONE_NUMBER = ""


def preproccess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = re.sub(r"\d+", "", text)
    text = text.strip()
    tokens = text.split()
    filtered_tokens = [word for word in tokens if word not in STOP_WORDS_ID]
    return " ".join(filtered_tokens)


def predict(text):
    try:
        with open(constants.MODEL_PATH, "rb") as file:
            saved_object = pickle.load(file)

        model = saved_object["model"]
        vectorizer = saved_object["vectorizer"]
        print(f"Model dan Vectorizer dari '{constants.MODEL_PATH}' berhasil dimuat.")
    except FileNotFoundError:
        print(f"Error: File model '{constants.MODEL_PATH}' tidak ditemukan.")
        exit()

    # bersihkan teks
    cleaned_text = preproccess_text(text)

    # ubah teks menjadi vektor angka
    text_features = vectorizer.transform([cleaned_text])

    # lakukan prediksi
    prediction_proba = model.predict_proba(text_features)
    scam_probability = prediction_proba[0][1]
    prediction_label = model.predict(text_features)[0]

    return scam_probability, prediction_label


def analyze_keywords(text):
    sorted_keywords = sorted(constants.KEYWORDS_SUSPICIOUS, key=len, reverse=True)
    keywords_pattern = r"\b(" + "|".join(re.escape(k) for k in sorted_keywords) + r")\b"
    found_keywords = re.findall(keywords_pattern, text, flags=re.IGNORECASE)
    return list(set(kw.lower() for kw in found_keywords)) if found_keywords else None


def analyze_phone_numbers(text):
    clean_text = re.sub(r"[\s()-]", "", text)
    phone_numbers = re.findall(r"(\+62\d{9,12}|0\d{9,12})", clean_text)
    if not phone_numbers:
        return []

    analyzed_results = []
    for num in phone_numbers:
        phone_type = "landline"
        if num.startswith("+628") or num.startswith("08"):
            phone_type = "seluler"

        analyzed_results.append({"number": num, "type": phone_type})
    return analyzed_results


def analyze_email_address(text):
    email_addresses = re.findall(
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text
    )
    if not email_addresses:
        return []

    analyzed_results = []
    for email in email_addresses:
        try:
            email_lower = email.lower()
            local_part, domain = email_lower.split("@")

            if domain in constants.FREE_EMAIL_PROVIDERS:
                analyzed_results.append(
                    {
                        "email": email,
                        "status": "free",
                        "reason": "Penyedia Gratis - Umum",
                    }
                )
                continue

            has_suspicious_tld = any(
                domain.endswith(tld) for tld in constants.SUSPICIOUS_TLDS
            )
            has_suspicious_prefix = any(
                local_part.startswith(p) for p in constants.SUSPICIOUS_PREFIXES
            )

            if has_suspicious_tld or has_suspicious_prefix:
                reasons = []
                if has_suspicious_tld:
                    reasons.append("TLD Aneh")
                if has_suspicious_prefix:
                    reasons.append("Prefix Generik")
                analyzed_results.append(
                    {
                        "email": email,
                        "status": "suspicious",
                        "reason": " & ".join(reasons),
                    }
                )
                continue

            analyzed_results.append(
                {
                    "email": email,
                    "status": "safe",
                    "reason": "Domain Kustom",
                }
            )
        except Exception:
            analyzed_results.append(
                {"email": email, "status": "unknown", "reason": "Format Salah"}
            )
    return analyzed_results


def analyze_urls(text):
    urls = re.findall(
        r"(https?:\/\/[^\s]+|www\.[^\s]+|(?<![@a-zA-Z0-9\-])(?:[a-zA-Z0-9]{3,}[a-zA-Z0-9\-]*|[a-zA-Z0-9])\.[a-zA-Z]{2,}(?:\/\S*)?(?![\w\-.]))",
        text,
    )
    if not urls:
        return []

    analyzed_results = []
    for url in urls:
        full_url = url if url.startswith("http") else "http://" + url

        domain_status = "common"
        domain_reason = "Ekstensi Umum"
        link_status_str = "unknown"
        domain_str = ""

        try:
            domain_str = urlparse(full_url).netloc.replace("www.", "")
            if domain_str:
                if any(tld in domain_str for tld in constants.SUSPICIOUS_TLDS):
                    domain_status = "suspicious"
                    domain_reason = "Ekstensi Sering Disalahgunakan"
        except Exception:
            domain_status = "unknown"
            domain_reason = "Domain tidak bisa diparsing"

        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(
                full_url, timeout=5, allow_redirects=True, headers=headers
            )
            if 200 <= response.status_code < 300:
                link_status_str = "active"
            else:
                link_status_str = "error"
        except requests.exceptions.Timeout:
            link_status_str = "timeout"
        except requests.exceptions.RequestException:
            link_status_str = "error"

        analyzed_results.append(
            {
                "url": full_url,
                "domain": domain_str,
                "domain_status": domain_status,
                "domain_reason": domain_reason,
                "link_status": link_status_str,
            }
        )
    return analyzed_results


def generate_conclusion(
    scam_probability: float,
    label: str,
    keyword_analysis: list | None,
    phone_analysis: list[dict],
    email_analysis: list[dict],
    url_analysis: list[dict],
) -> str:
    if label == 1:
        if scam_probability > 0.9:
            strengths = constants.STRENGTH_SCAM_09
        elif scam_probability > 0.7:
            strengths = constants.STRENGTH_SCAM_7
        else:
            strengths = constants.STRENGTH_SCAM

        evidence_list = []
        if keyword_analysis:
            evidence_list.append("ditemukannya kata-kata kunci mencurigakan")
        if phone_analysis and any(p["type"] == "seluler" for p in phone_analysis):
            evidence_list.append("penggunaan nomor seluler (HP) yang mencurigakan")
        if email_analysis and any(
            e["status"] in ["suspicious", "free"] for e in email_analysis
        ):
            evidence_list.append("penggunaan alamat email tidak resmi/berbahaya")
        if url_analysis and any(
            u["domain_status"] == "suspicious" for u in url_analysis
        ):
            evidence_list.append("penggunaan tautan dengan domain berbahaya")

        evidence_text = ""
        if evidence_list:
            evidence_intro = random.choice(constants.EVIDENCE_SCAM)
            if len(evidence_list) > 1:
                evidence_items = (
                    ", ".join(evidence_list[:-1]) + f", dan {evidence_list[-1]}"
                )
            else:
                evidence_items = evidence_list[0]
            evidence_text = f"{evidence_intro} {evidence_items}."

        conclusion = (
            f"{random.choice(constants.OPENING_SCAM)} {random.choice(strengths)} "
            f"{evidence_text} {random.choice(constants.REC_SCAM)}"
        )
        return conclusion.replace("  ", " ")
    else:
        return (
            f"{random.choice(constants.OPENING)} {random.choice(constants.CONCLUSION)} "
            f"{random.choice(constants.CAUTION)}"
        ).replace("  ", " ")
