import boto3
import json

bedrock_agent_runtime = boto3.client('bedrock-agent-runtime', region_name='us-east-1')

KNOWLEDGE_BASE_ID = "YOUR_KB_ID"
MODEL_ARN = "arn:aws:bedrock:us-east-1::foundation-model/anthropic.claude-3-haiku-20240307-v1:0"

query = "Berapa limit vCPU dan RAM maksimum untuk pengujian internal pada SOP Modul 5?"

response = bedrock_agent_runtime.retrieve_and_generate(
    input={'text': query},
    retrieveAndGenerateConfiguration={
        'type': 'KNOWLEDGE_BASE',
        'knowledgeBaseConfiguration': {
            'knowledgeBaseId': KNOWLEDGE_BASE_ID,
            'modelArn': MODEL_ARN
        }
    }
)

print("=== JAWABAN MODEL RAG ===")
print(response['output']['text'])

print("\n=== CITATION / SUMBER DOKUMEN DUMMY YANG DIGUNAKAN ===")
for citation in response.get('citations', []):
    for ref in citation.get('retrievedReferences', []):
        print(f"- File S3: {ref['location']['s3Location']['uri']}")
        print(f"  Snippet Teks: {ref['content']['text'].strip()[:150]}...\n")