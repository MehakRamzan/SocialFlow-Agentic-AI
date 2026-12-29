import os
import httpx
from dotenv import load_dotenv

load_dotenv()

token_id = os.getenv("MODAL_PROXY_TOKEN_ID")
token_secret = os.getenv("MODAL_PROXY_TOKEN_SECRET")
base_url = os.getenv("MODAL_BASE_URL")

headers = {
    "Authorization": f"Bearer {token_id}.{token_secret}"
}

print("Testing Modal connection...")

response = httpx.get(
    f"{base_url.rstrip('/')}/models",
    headers=headers,
    timeout=180
)

print("Status Code:", response.status_code)
print("Response:", response.text[:1000])