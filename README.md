# Take Home Test – Data Engineer  
### Asep Sudirman

Repository ini berisi implementasi lengkap untuk tugas Data Engineer yang terdiri dari:

1. **Scraping data dari public API**
2. **Transformasi sederhana → simpan ke Parquet**
3. **Upload hasil ke Cloud Storage (MinIO S3 Compatible)**
4. **Orkestrasi menggunakan n8n + Docker Compose**
5. **Dokumen desain arsitektur (Part 2)**

Repo ini dirancang agar mudah dijalankan ulang, modular, dan mendemonstrasikan kemampuan end-to-end data pipeline modern.

---

# 🚀 Struktur Repository

takehome-data-engineer-asepsudirman/
├─ part1_scraper/
│  ├─ scraper.py
│  ├─ upload_to_minio.py
│  ├─ upload_stream.py
│  ├─ __init__.py
│
├─ part2_design/
│  ├─ ARCHITECTURE.md
│  ├─ diagrams_ASCII.txt
│
├─ n8n/
│  ├─ workflow_takehome.json
│
├─ docker-compose.yml
├─ requirements.txt
├─ RUNBOOK.md
├─ Makefile
├─ README.md
└─ .gitignore

---

# 🧩 Part 1 — Data Scraping + Upload ke S3 (MinIO)

## 1.1 Instalasi dependencies
pip install -r requirements.txt

## 1.2 Menjalankan Scraper
python part1_scraper/scraper.py

Hasil akan tersimpan di:

- `data/bronze/*.json`
- `data/silver/*.parquet`

## 1.3 Menjalankan uploader ke MinIO
Pastikan Docker Compose berjalan:

docker compose up -d

Lalu:

python part1_scraper/upload_to_minio.py

---

# 🧩 Part 2 — Orkestrasi dengan n8n

n8n berjalan otomatis menggunakan Docker Compose pada port:

👉 http://localhost:5678/

Workflow contoh disediakan di:

n8n/workflow_takehome.json

---

# 🗄️ Cloud Storage (MinIO)

MinIO berjalan di port:

- Console: http://localhost:9001  
- API: http://localhost:9000  
- Username: `minioadmin`  
- Password: `minioadmin`

Bucket hasil upload: **silver**

---

# 📘 Part 2 — Desain Arsitektur

Dokumen lengkap berada di:

part2_design/ARCHITECTURE.md

Berisi:
- Arsitektur Data Platform
- Integrasi POS, ERP, dan Google Sheets
- Data Quality
- Monitoring & Alerting
- Cost Optimization
- Diagram ASCII

---

# 🧪 Testing

make test-minio

---

# 🔄 Backfill & Recovery

Lihat `RUNBOOK.md`.

---

# 🧑‍💻 Author

**Asep Sudirman**  
Data Engineer / IT Infrastructure  
LinkedIn: https://linkedin.com/in/asepsudirman