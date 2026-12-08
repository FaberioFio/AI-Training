import boto3
import glob
import json

session = boto3.Session(profile_name="ai-training", region_name="us-east-1")
bedrock = session.client("bedrock-runtime")

pii_files = sorted(glob.glob("dummy_dataset/pii_logs/*.json"))
if not pii_files:
    raise FileNotFoundError(
        "File PII dummy tidak ditemukan. Jalankan 00_setup_generate_dummy_data.py terlebih dahulu."
    )

with open(pii_files[0], "r", encoding="utf-8") as f:
    log = json.load(f)

prompt_sensitif = log["raw_prompt"]
print("=== INPUT PROMPT DENGAN DATA SENSITIF PII ===")
print(prompt_sensitif)

MODEL_ID = "anthropic.claude-haiku-4-5-20251001-v1:0"
GUARDRAIL_ID = "arn:aws:bedrock:us-east-1:220784048388:guardrail/aqnkbzu0z33p"
GUARDRAIL_VERSION = "DRAFT"

response = bedrock.converse(
    modelId=MODEL_ID,
    messages=[
        {"role": "user", "content": [{"text": prompt_sensitif}]}
    ],
    inferenceConfig={"maxTokens": 300},
    guardrailConfig={
        "guardrailIdentifier": GUARDRAIL_ID,
        "guardrailVersion": GUARDRAIL_VERSION,
        "trace": "enabled",
    },
)

print("\n=== OUTPUT BEDROCK (SETELAH MASUK GUARDRAIL PII) ===")
print(f"Status Guardrail: {response['stopReason']}")
for block in response["output"]["message"].get("content", []):
    if "text" in block:
        print(block["text"])