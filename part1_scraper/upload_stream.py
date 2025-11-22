import os
from minio import Minio

client = Minio(
    "172.25.112.1:9000",
    access_key="minioadmin",
    secret_key="minioadmin",
    secure=False
)

file_path = "data/silver/breweries_20251122.parquet"

if not os.path.exists(file_path):
    print("File not found:", file_path)
    exit()

size = os.path.getsize(file_path)

with open(file_path, "rb") as f:
    client.put_object(
        "silver",
        "breweries_stream.parquet",
        f,
        length=size
    )

print("Upload stream OK.")