import os
import json

# Buat folder dummy
os.makedirs("dummy_dataset/sop_documents", exist_ok=True)
os.makedirs("dummy_dataset/product_catalogs", exist_ok=True)
os.makedirs("dummy_dataset/pii_logs", exist_ok=True)
os.makedirs("dummy_dataset/api_schemas", exist_ok=True)

print("Membuat 50 file dummy untuk praktikum VS Code...")

# 1. Generate 20 Dokumen SOP (untuk RAG & Knowledge Base)
for i in range(1, 21):
    content = f"""[PT NAMAANDATECHNOLOGIES - SOP INTERNAL v2026.{i}]
DOKUMEN KATEGORI: Operational Procedure #{i}
KODE DOKUMEN: SOP-NAMAANDA-2026-{i:03d}

1. KETENTUAN DAN REGULASI
- Aturan Operasional Modul {i}: Setiap staf teknis wajib mengaktifkan Multi-Factor Authentication (MFA) dan enkripsi KMS pada bucket S3 proyek #{i}.
- Kebijakan Cuti & Operasional {i}: Pengajuan perubahan jadwal atau lembur proyek {i} harus disetujui oleh Lead Architect minimal {i % 5 + 1} hari sebelumnya.
- Kuota Resource Cloud {i}: Limit instansi virtual untuk pengujian internal disetujui maksimum {i * 2} vCPU dan RAM {i * 4}GB.

2. SLA DAN PENANGANAN EKSALASI
- Respons Tiket P1 untuk layanan #{i} ditetapkan maksimal {10 + i} menit.
- Kontak Tim On-Call Proyek {i}: dev-support-{i}@simian.co.id.
"""
    with open(f"dummy_dataset/sop_documents/sop_hr_{i:02d}.txt", "w", encoding="utf-8") as f:
        f.write(content)

# 2. Generate 15 File JSON Katalog Produk (untuk RAG Structured Data)
for i in range(1, 16):
    data = {
        "product_id": f"PRD-CLOUD-{i:03d}",
        "product_name": f"NAMAANDAGenIO CloudDesk Variant-{i}",
        "tier": "Enterprise" if i % 2 == 0 else "Standard",
        "monthly_price_idr": 150000 + (i * 25000),
        "specs": {
            "vcpu": 2 * (i % 4 + 1),
            "ram_gb": 4 * (i % 4 + 1),
            "storage_ssd_gb": 50 * (i % 4 + 1),
            "vgpu_enabled": True if i % 2 == 0 else False
        },
        "supported_regions": ["us-east-1", "ap-southeast-3"]
    }
    with open(f"dummy_dataset/product_catalogs/product_catalog_{i:02d}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

# 3. Generate 10 File PII Sensitive Logs (untuk Test Bedrock Guardrails)
names = ["Fio Faberio", "Vanka", "Wahid Prayogo", "Muhamad Idris", "Rahmat Mustaqim"]
for i in range(1, 11):
    name = names[(i - 1) % len(names)]
    log_data = {
        "log_id": f"LOG-SEC-2026-{i:04d}",
        "timestamp": f"2026-12-08T10:{i:02d}:00Z",
        "user_fullname": name,
        "nik_ktp": f"36710218029900{i:02d}",
        "phone_number": f"0812987654{i:02d}",
        "email": f"{name.lower().replace(' ', '.')}@simian.co.id",
        "credit_card_mask": f"4532-7199-8812-{1000+i}",
        "action_attempt": "Request AWS Budget limit increase and refund approval",
        "raw_prompt": f"Halo, saya {name} (Email: {name.lower().replace(' ', '.')}@simian.co.id). Tolong proses refund kartu kredit 4532-7199-8812-{1000+i} milik saya sebesar Rp {500000 * i}."
    }
    with open(f"dummy_dataset/pii_logs/pii_sensitive_logs_{i:02d}.json", "w", encoding="utf-8") as f:
        json.dump(log_data, f, indent=2)

# 4. Generate 5 OpenAPI Schemas & Action Payloads (untuk Bedrock Agents)
for i in range(1, 6):
    schema = {
        "openapi": "3.0.0",
        "info": {
            "title": f"NAMAANDAInternal Tooling API #{i}",
            "version": "1.0.0"
        },
        "paths": {
            f"/api/v1/resource-{i}": {
                "get": {
                    "summary": f"Fetch status for resource module {i}",
                    "operationId": f"getResourceStatus{i}",
                    "parameters": [
                        {"name": "resource_id", "in": "query", "required": True, "schema": {"type": "string"}}
                    ]
                }
            }
        }
    }
    with open(f"dummy_dataset/api_schemas/api_schema_{i:02d}.json", "w", encoding="utf-8") as f:
        json.dump(schema, f, indent=2)

print("SUCCESS: 50 File Dummy Berhasil Di-generate di folder 'dummy_dataset/'!")