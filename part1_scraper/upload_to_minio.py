import os
from minio import Minio
from datetime import datetime

# WSL → Host docker address
MINIO_ENDPOINT = "172.25.112.1:9000"

def upload():
    client = Minio(
        MINIO_ENDPOINT,
        access_key="minioadmin",
        secret_key="minioadmin",
        secure=False
    )

    bucket = "silver"
    if not client.bucket_exists(bucket):
        client.make_bucket(bucket)

    # use latest parquet file
    silver_dir = "data/silver"
    files = [f for f in os.listdir(silver_dir) if f.endswith(".parquet")]
    newest = max(files)

    path = os.path.join(silver_dir, newest)

    print("Uploading:", path)

    client.fput_object(
        bucket_name=bucket,
        object_name=newest,
        file_path=path
    )

    print("Uploaded to bucket:", bucket)

if __name__ == "__main__":
    upload()