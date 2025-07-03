import boto3
import os
import logging
from dotenv import load_dotenv
from botocore.exceptions import ClientError

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)

# Initialize S3 client
s3 = boto3.client(
    "s3",
    endpoint_url=os.getenv("S3_ENDPOINT"),
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_REGION")
)

# ---------- Utility: Sanitize Bucket Name ----------
def sanitize_bucket_name(name):
    # Convert to lowercase and remove invalid characters
    return ''.join(c for c in name.lower() if c.isalnum() or c in ['-', '_'])

# ---------- Bucket Creation ----------
def create_bucket(bucket_name):
    bucket_name = sanitize_bucket_name(bucket_name)
    try:
        s3.create_bucket(Bucket=bucket_name)
        logging.info(f"Bucket created: {bucket_name}")
    except ClientError as e:
        if e.response['Error']['Code'] != 'BucketAlreadyOwnedByYou':
            logging.error(f"Bucket creation failed: {e}")
            raise
        else:
            logging.info(f"Bucket already exists: {bucket_name}")

# ---------- Upload File ----------
def upload_file(bucket_name, filename, file_bytes):
    bucket_name = sanitize_bucket_name(bucket_name)
    create_bucket(bucket_name)
    s3.put_object(Bucket=bucket_name, Key=filename, Body=file_bytes)
    logging.info(f"Uploaded {filename} to {bucket_name}")
    return f"{filename} uploaded to {bucket_name}"

# ---------- List Files ----------
def list_files(bucket_name):
    bucket_name = sanitize_bucket_name(bucket_name)
    try:
        response = s3.list_objects_v2(Bucket=bucket_name)
        if 'Contents' in response:
            return [obj['Key'] for obj in response['Contents']]
        else:
            return []
    except ClientError as e:
        logging.error(f"Failed to list files: {e}")
        return []

# ---------- Delete File ----------
def delete_file(bucket_name, filename):
    bucket_name = sanitize_bucket_name(bucket_name)
    s3.delete_object(Bucket=bucket_name, Key=filename)
    logging.info(f"Deleted {filename} from {bucket_name}")
    return f"{filename} deleted from {bucket_name}"

# ---------- Download/Get File ----------
def get_file(bucket_name, filename):
    bucket_name = sanitize_bucket_name(bucket_name)
    try:
        response = s3.get_object(Bucket=bucket_name, Key=filename)
        logging.info(f"Fetched file: {filename} from {bucket_name}")
        return response["Body"].read()
    except ClientError as e:
        if e.response['Error']['Code'] == 'NoSuchKey':
            logging.warning(f"File not found: {filename}")
            raise FileNotFoundError("File does not exist.")
        else:
            logging.error(f"Error fetching file: {e}")
            raise
