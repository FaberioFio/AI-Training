import boto3

session = boto3.Session(profile_name="ai-training", region_name="us-east-1")
bedrock_agent_runtime = session.client("bedrock-agent-runtime")
bedrock_runtime = session.client("bedrock-runtime")

KNOWLEDGE_BASE_ID = "YOUR_KB_ID"
MODEL_ARN = "arn:aws:bedrock:us-east-1::foundation-model/anthropic.claude-3-haiku-20240307-v1:0"

query = "Berapa limit vCPU dan RAM maksimum untuk pengujian internal pada SOP Modul 5?"

if KNOWLEDGE_BASE_ID == "YOUR_KB_ID":
    raise ValueError("Isi KNOWLEDGE_BASE_ID dengan ID Knowledge Base Anda.")

retrieval_response = bedrock_agent_runtime.retrieve(
    knowledgeBaseId=KNOWLEDGE_BASE_ID,
    retrievalQuery={"text": query},
    retrievalConfiguration={
        "managedSearchConfiguration": {
            "numberOfResults": 5,
        }
    },
)

sources = []
for result in retrieval_response.get("retrievalResults", []):
    text = result.get("content", {}).get("text", "").strip()
    if not text:
        continue

    location = result.get("location", {})
    source_location = (
        location.get("s3Location", {}).get("uri")
        or location.get("webLocation", {}).get("url")
        or location.get("customDocumentLocation", {}).get("id")
        or result.get("documentId")
        or "Sumber tidak diketahui"
    )
    sources.append((source_location, text))

if not sources:
    print("Tidak ada sumber relevan yang ditemukan di Knowledge Base.")
else:
    context = "\n\n".join(
        f"[{index}] {text}" for index, (_, text) in enumerate(sources, start=1)
    )
    prompt = (
        "Jawab pertanyaan hanya berdasarkan sumber berikut. "
        "Cantumkan nomor sumber seperti [1] pada klaim yang didukung. "
        "Jika sumber tidak cukup, nyatakan bahwa informasinya tidak ditemukan.\n\n"
        f"Sumber:\n{context}\n\nPertanyaan: {query}"
    )

    response = bedrock_runtime.converse(
        modelId=MODEL_ARN,
        messages=[{"role": "user", "content": [{"text": prompt}]}],
        inferenceConfig={"maxTokens": 500},
    )

    print("=== JAWABAN MODEL RAG ===")
    for block in response["output"]["message"].get("content", []):
        if "text" in block:
            print(block["text"])

    print("\n=== SUMBER DOKUMEN YANG DIAMBIL ===")
    for index, (source_location, text) in enumerate(sources, start=1):
        print(f"[{index}] {source_location}")
        print(f"    {text[:300].strip()}...\n")