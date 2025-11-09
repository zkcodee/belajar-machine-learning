KEYWORDS_SUSPICIOUS = [
    "selamat",
    "hadiah",
    "undian",
    "memenangkan",
    "pemenang",
    "klik",
    "transfer",
    "segera",
    "admin",
    "biaya",
    "pajak",
    "gaji",
    "promo",
    "diskon",
    "gratis",
    "uang tunai",
]

DATASET_PATH = "dataset.csv"
MODEL_PATH = "model.pkl"

FREE_EMAIL_PROVIDERS = [
    "gmail.com",
    "yahoo.com",
    "outlook.com",
    "hotmail.com",
    "aol.com",
    "mail.com",
    "proton.me",
    "protonmail.com",
    "yandex.com",
    "gmx.com",
    "icloud.com",
    "zoho.com",
]

EMAIL_SUSPICIOUS_PREFIXES = {
    "admin",
    "support",
    "info",
    "cs",
    "help",
    "bantuan",
    "layanan",
    "verification",
    "verifikasi",
    "no-reply",
    "noreply",
    "security",
    "keamanan",
    "billing",
    "payment",
    "pembayaran",
    "admin-",
    "support-",
    "info-",
    "cs-",
}

SUSPICIOUS_TLDS = [
    ".xyz",
    ".top",
    ".live",
    ".info",
    ".club",
    ".site",
    ".online",
    ".shop",
    ".icu",
    ".biz",
    ".work",
    ".click",
    ".link",
    ".buzz",
    ".loan",
    ".win",
    ".party",
    ".tk",
    ".ml",
    ".ga",
    ".cf",
    ".gq",
]

OPENING = [
    "Setelah dianalisis,",
    "Berdasarkan pemeriksaan kami,",
    "Hasilnya menunjukkan bahwa",
    "Setelah kami periksa,",
    "Dari hasil pemindaian,",
    "Pesan ini telah ditinjau dan",
]

CONCLUSION = [
    "teks ini kemungkinan besar aman dan bukan merupakan penipuan.",
    "tidak ditemukan indikasi kuat adanya upaya penipuan dalam pesan ini.",
    "pesan ini terlihat aman dan tidak mengandung ancaman berbahaya.",
    "tidak ada tanda-tanda penipuan dalam teks ini.",
    "kami tidak menemukan elemen berbahaya atau mencurigakan.",
    "teks ini tampaknya asli dan tidak bertujuan menipu.",
    "pesan ini terindikasi aman.",
]

CAUTION = [
    "Meskipun begitu, selalu waspada dan jangan pernah memberikan data pribadi sembarangan.",
    "Namun, tetaplah berhati-hati saat berinteraksi dengan pesan dari sumber yang tidak dikenal.",
    "Pastikan Anda selalu memeriksa kembali keaslian informasi sebelum bertindak.",
    "Tetap waspada dan pastikan Anda memverifikasi pengirimnya sebelum membalas.",
    "Walaupun aman, kehati-hatian adalah kunci. Jangan bagikan data sensitif.",
]

OPENING_SCAM = [
    "Setelah analisis mendalam,",
    "Berdasarkan pemeriksaan sistem kami,",
    "Hasil analisis menunjukkan bahwa",
    "Verifido menemukan bahwa",
    "Peringatan! Setelah ditinjau,",
    "Hasil pemindaian kami menyimpulkan bahwa",
    "Harap berhati-hati, analisis kami menemukan",
]

STRENGTH_SCAM_09 = [
    "ada bukti yang sangat kuat bahwa teks ini adalah penipuan.",
    "teks ini memiliki indikasi penipuan yang sangat tinggi.",
    "hampir dapat dipastikan bahwa ini adalah pesan berbahaya.",
    "semua tanda menunjukkan bahwa ini adalah upaya penipuan yang jelas.",
    "ini adalah skema penipuan yang terdeteksi dan sangat berbahaya.",
]

STRENGTH_SCAM_7 = [
    "ada indikasi kuat bahwa teks ini adalah penipuan.",
    "teks ini kemungkinan besar adalah upaya penipuan.",
    "pesan ini sangat mencurigakan dan berpotensi menipu.",
    "pesan ini memiliki banyak ciri-ciri khas upaya penipuan.",
    "kami mendeteksi adanya risiko tinggi penipuan dalam teks ini.",
]

STRENGTH_SCAM = [
    "ada beberapa tanda bahwa teks ini mungkin penipuan.",
    "teks ini mengandung beberapa elemen yang mencurigakan.",
    "ada kemungkinan bahwa ini adalah upaya penipuan.",
    "pesan ini menunjukkan beberapa 'red flag' yang perlu diwaspadai.",
    "kami menyarankan kehati-hatian karena ada beberapa indikasi penipuan.",
]

EVIDENCE_SCAM = [
    "Hal ini didukung oleh",
    "Beberapa petunjuknya adalah",
    "Penyebabnya antara lain",
    "Bukti yang kami temukan termasuk",
    "Ini terdeteksi dari",
    "Kami menyimpulkan ini berdasarkan",
]

REC_SCAM = [
    "Sangat disarankan untuk mengabaikan dan menghapus pesan ini.",
    "Mohon untuk tidak mengklik tautan atau memberikan informasi pribadi apa pun.",
    "Demi keamanan, sebaiknya blokir pengirim pesan ini.",
    "Jangan balas pesan ini, jangan klik tautan apa pun, dan segera hapus.",
    "Interaksi lebih lanjut dengan pesan ini tidak disarankan. Harap abaikan.",
    "Lindungi diri Anda dengan tidak merespons dan memblokir kontaknya.",
]
