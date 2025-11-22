# RUNBOOK – Take Home Test Data Engineer

Dokumen ini berisi prosedur pemulihan pipeline, backfill, dan troubleshooting.

---

# 1. Start & Stop Services

## Start:
docker compose up -d

## Stop:
docker compose down

---

# 2. Jalankan ulang scraper

python part1_scraper/scraper.py

---

# 3. Upload ulang hasil ke MinIO

python part1_scraper/upload_to_minio.py

---

# 4. Backfill Data

1. Hapus folder:
   data/silver/
   data/bronze/

2. Jalankan scraper ulang.

---

# 5. Cek MinIO Bucket

Buka:
http://localhost:9001/browser

Bucket: **silver**

---

# 6. Troubleshooting

## Error: Cannot connect to MinIO
- Pastikan docker compose berjalan
- Cek port 9000 & 9001 free
- Jika pakai WSL:
  gunakan endpoint: 172.25.112.1:9000

## Error Parquet empty
- Cek apakah API endpoint masih aktif
- Cek permission folder data/

---

# 7. Testing Koneksi

python - << 'EOF'
from minio import Minio
client = Minio("172.25.112.1:9000", "minioadmin", "minioadmin", secure=False)
print(client.list_buckets())
EOF