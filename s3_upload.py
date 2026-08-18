import boto3

BUCKET_NAME = "suraj-aws-ai-learning-2026-001"
FILE_NAME = "hello.txt"
S3_KEY = "hello.txt"

s3 = boto3.client("s3")

try:
    s3.upload_file(
        FILE_NAME,
        BUCKET_NAME,
        S3_KEY
    )

    print("File uploaded successfully!")
    print(f"File: {FILE_NAME}")
    print(f"Bucket: {BUCKET_NAME}")
    print(f"S3 Key: {S3_KEY}")

except Exception as e:
    print("Upload failed!")
    print("Error:", e)

