start:
	docker compose up -d

stop:
	docker compose down

scrape:
	python part1_scraper/scraper.py

upload:
	python part1_scraper/upload_to_minio.py

test-minio:
	python - << 'EOF'
from minio import Minio
c=Minio("172.25.112.1:9000","minioadmin","minioadmin",secure=False)
print(c.list_buckets())
EOF