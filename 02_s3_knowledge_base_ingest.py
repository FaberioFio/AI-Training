import boto3
import glob
import os

s3 = boto3.client('s3', region_name='us-east-1')
bedrock_agent = boto3.client('bedrock-agent', region_name='us-east-1')

BUCKET_NAME = "your-ai-essentials-rag-bucket-name"
KNOWLEDGE_BASE_ID = "YOUR_KB_ID"
DATA_SOURCE_ID = "YOUR_DATA_SOURCE_ID"

# 1. Auto-upload 20 File SOP ke S3
sop_files = glob.glob("dummy_dataset/sop_documents/*.txt")
print(f"Mengunggah {len(sop_files)} file SOP ke S3 Bucket: {BUCKET_NAME}...")

for file_path in sop_files:
    file_name = os.path.basename(file_path)
    s3.upload_file(file_path, BUCKET_NAME, f"sop_documents/{file_name}")
    print(f"Uploaded: {file_name}")

# 2. Trigger Sync Ingestion Job di Bedrock KB
print("\nMemulai Ingestion Job (Sync) di Bedrock Knowledge Base...")
sync_response = bedrock_agent.start_ingestion_job(
    knowledgeBaseId=KNOWLEDGE_BASE_ID,
    dataSourceId=DATA_SOURCE_ID
)

job_id = sync_response['ingestionJob']['ingestionJobId']
print(f"Ingestion Job Berhasil Dimulai! Job ID: {job_id}")