import boto3
import json
import glob

# Client Bedrock us-east-1
bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')

# Ambil salah satu file dari 10 file PII dummy
pii_files = glob.glob("dummy_dataset/pii_logs/*.json")

with open(pii_files[0], 'r') as f:
    log = json.load(f)

prompt_sensitif = log['raw_prompt']
print(f"=== INPUT PROMPT DENGAN DATA SENSITIF PII ===")
print(prompt_sensitif)

# Guardrail di akun AWS 220784048388 (us-east-1)
GUARDRAIL_ID = "arn:aws:bedrock:us-east-1:220784048388:guardrail/aqnkbzu0z33p"
GUARDRAIL_VERSION = "DRAFT"

payload = {
    "anthropic_version": "bedrock-2023-05-31",
    "max_tokens": 250,
    "messages": [{"role": "user", "content": prompt_sensitif}]
}

try:
    response = bedrock.invoke_model(
        modelId="anthropic.claude-3-haiku-20240307-v1:0",
        contentType="application/json",
        accept="application/json",
        body=json.dumps(payload),
        guardrailIdentifier=GUARDRAIL_ID,
        guardrailVersion=GUARDRAIL_VERSION,
        trace="ENABLED"
    )
    result = json.loads(response['body'].read())
    print("\n=== OUTPUT BEDROCK (SETELAH MASUK GUARDRAIL PII) ===")
    print(result['content'][0]['text'])
except Exception as e:
    print(f"\nError/Guardrail Interception: {e}")