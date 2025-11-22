# Take Home Test – Data Engineer
Asep Sudirman

## 1. Overview

Perusahaan memiliki tiga sumber data utama:

- POS System: transaksi harian dari toko fisik
- ERP System: inventory, supplier, finance
- Google Sheets: data operasional, sales, marketing

Target pipeline:

- Semua data terkonsolidasi ke Data Lake atau Data Warehouse
- Latency maksimal 1 hari
- Pipeline harus scalable, reliable, dan mudah dirawat

Arsitektur berikut menggunakan pendekatan modular dan cost-efficient.

## 2. High-Level Architecture Diagram (ASCII)
                    +---------------------+
                    |     POS System      |
                    +----------+----------+
                               |
                               v
                        (Batch Extract)
                               |
                    +----------+----------+
                    |     Extract Layer   |
                    |   (Airflow / n8n)   |
                    +----------+----------+
                               |
        +----------------------+-----------------------+
        |                      |                       |
        v                      v                       v
  +-----+-----+        +-------+-------+       +-------+-------+
  |  POS Raw  |        |  ERP Raw      |       | Google Sheets |
  | (Bronze)  |        |  (Bronze)     |       | (Bronze)      |
  +-----+-----+        +-------+-------+       +-------+-------+
        \                     |                       /
         \                    |                      /
          \                   |                     /
           \                  |                    /
            v                 v                   v
                    +---------------------+
                    |   Processing Layer  |
                    | (dbt / Pandas etc.) |
                    +---------+-----------+
                              |
                              v
                     +--------+--------+
                     |    Silver Zone  |
                     +--------+--------+
                              |
                              v
                     +--------+--------+
                     |    Gold Zone    |
                     | BI-ready tables |
                     +--------+--------+
                              |
                              v
                 +---------------------------+
                 | BI / Dashboard / Reports |
                 +---------------------------+

## 3. Teknologi / Stack yang Digunakan

1. Storage:
   - MinIO (local S3-compatible)
   - Format file: Parquet
   Alasan: cepat, murah, kolumnar, ideal untuk analytics.

2. Orkestrasi:
   - n8n untuk workflow sederhana
   - Airflow (opsional untuk DAG kompleks)

3. Transformasi:
   - Python + Pandas
   - dbt (opsional jika ingin SQL-based modeling)

4. Warehouse:
   - DuckDB (local), BigQuery / Redshift / Snowflake (cloud)

5. Monitoring:
   - n8n execution logs
   - Airflow UI, jika digunakan

6. CI/CD (opsional):
   - GitHub Actions

## 4. Strategi Integrasi Tiap Sumber Data

### 4.1 POS System

Mode extract:
- Batch harian
- Gunakan timestamp incremental (updated_at)
- Simpan raw di bucket: `pos/bronze/YYYY/MM/DD/`

Tujuan:
- Menjamin tidak ada duplikasi
- Bisa backfill kapan saja

### 4.2 ERP System

ERP biasanya punya data:
- Journal entries
- Purchase order
- Inventory movement
- General ledger (GL)

Strategi:
- Export API atau dump SQL
- Simpan schema version di metadata
- Lakukan transformasi ke bentuk normalized

### 4.3 Google Sheets

Tantangan:
- Format tidak konsisten
- Banyak sheet (ratusan)
- Bisa berubah kapan saja

Strategi:
- Gunakan Google Drive API
- Maintain daftar sheet_id di file metadata
- Hanya fetch jika ada perubahan (lastModifiedTime)
- Simpan di folder `sheets/bronze/...`

## 5. Data Quality Checks

Gunakan dua level:

### Level 1 – Basic
- Not null checks
- Unique key checks
- Row count validation
- Schema drift detection

### Level 2 – Advanced
- Distribution checks
- Outlier detection
- Referential integrity

Tools:
- Python scripts
- dbt tests
- n8n notifications

## 6. Monitoring, Alerting & Recovery

### Monitoring:
- n8n Execution Log
- Airflow Web UI (jika dipakai)

### Alerting:
- Notifikasi WhatsApp / Email via n8n
- Trigger jika:
  - File gagal di-upload
  - Row count janggal
  - API tidak merespons

### Recovery:
- Backfill dari Bronze Zone
- Rerun task gagal
- Versi file tetap disimpan (audit-friendly)

## 7. Cost Optimization

- Gunakan Parquet (lebih kecil dibanding CSV)
- Pisahkan storage dan compute
- Jalankan pipeline malam hari (off-peak)
- Gunakan object storage (lebih murah)
- Hanya simpan raw 90 hari (lifecycle policy)

## 8. Kesimpulan

Arsitektur ini memberikan:

- Pemisahan Bronze → Silver → Gold yang jelas
- Orkestrasi sederhana namun scalable
- Data quality terjaga
- Dapat digunakan untuk real-case di perusahaan retail/operasional
- Hemat biaya dan mudah dirawat

Pipeline ini sudah memenuhi:
- Scalability
- Maintainability
- Reproducibility
- Auditability