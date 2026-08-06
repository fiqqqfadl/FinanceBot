# 💰 FinanceBot

Bot Telegram untuk mencatat pemasukan dan pengeluaran secara cepat menggunakan **Telegram**, **Python**, dan **Google Spreadsheet** sebagai database.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Telegram](https://img.shields.io/badge/Telegram-Bot-26A5E4)
![Google Sheets](https://img.shields.io/badge/Database-Google%20Sheets-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

* ➕ Tambah pemasukan
* ➖ Tambah pengeluaran
* 📊 Ringkasan keuangan
* 📅 Riwayat transaksi
* 💰 Format otomatis Rupiah
* 🧾 OCR struk untuk mendeteksi nominal
* ☁️ Penyimpanan data menggunakan Google Spreadsheet
* 🤖 Mudah digunakan langsung melalui Telegram

---

## 📸 Preview

> Tambahkan screenshot atau GIF bot di sini.

```text
/start

Halo 👋

Pilih menu:

💸 Tambah Pengeluaran
💵 Tambah Pemasukan
📊 Ringkasan
📅 Riwayat
⚙️ Pengaturan
```

---

## 🏗️ Arsitektur

```text
Telegram User
      │
      ▼
Telegram Bot (Python)
      │
      ▼
Google Apps Script
      │
      ▼
Google Spreadsheet
```

---

## 📂 Struktur Project

```text
FinanceBot/
│
├── handlers/
├── keyboards/
├── services/
│   ├── api.py
│   ├── ocr.py
│   └── spreadsheet.py
│
├── states/
├── utils/
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

---

## 🚀 Instalasi

Clone repository

```bash
git clone https://github.com/fiqqqfadl/FinanceBot.git
cd FinanceBot
```

### Buat Virtual Environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependency

```bash
pip install -r requirements.txt
```

---

## ⚙️ Konfigurasi

Buat file `.env`

```env
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN

API_URL=https://script.google.com/macros/s/XXXXXXXX/exec

OCR_API_KEY=YOUR_OCR_API_KEY
```

---

## ▶️ Menjalankan Bot

```bash
python main.py
```

---

## 📊 Database

Bot menggunakan **Google Spreadsheet** sebagai database sehingga tidak memerlukan database server seperti MySQL atau PostgreSQL.

Contoh struktur data:

| Tanggal    | Jenis       | Nominal | Keterangan |
| ---------- | ----------- | ------: | ---------- |
| 06/08/2026 | Pengeluaran |  25.000 | Makan      |
| 06/08/2026 | Pemasukan   | 150.000 | Gaji       |

---

## 🧾 OCR Struk

Bot dapat membaca nominal dari foto struk.

Contoh:

```text
User:
(kirim foto struk)

Bot:
Nominal terdeteksi

Rp27.500

Silakan masukkan keterangan transaksi.
```

---

## 🛠️ Tech Stack

* Python
* python-telegram-bot
* Google Apps Script
* Google Spreadsheet
* REST API
* OCR

---

## 📌 Roadmap

* [x] Tambah transaksi
* [x] Ringkasan keuangan
* [x] OCR struk
* [ ] Multi User
* [ ] Multi Spreadsheet
* [ ] Dashboard Web
* [ ] Export Excel
* [ ] Grafik pengeluaran
* [ ] Budget bulanan
* [ ] Kategori otomatis

---

## 🤝 Contributing

Kontribusi sangat diterima.

1. Fork repository.
2. Buat branch baru.
3. Commit perubahan.
4. Push ke branch.
5. Buat Pull Request.

---

## 📄 License

Project ini menggunakan lisensi **MIT**.

---

## 👨‍💻 Author

**Rofiq Fadli Nurrohman**

GitHub: https://github.com/fiqqqfadl
