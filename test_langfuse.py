
import os
from dotenv import load_dotenv

load_dotenv(override=True)

public_key = os.getenv("LANGFUSE_PUBLIC_KEY", "")
secret_key = os.getenv("LANGFUSE_SECRET_KEY", "")
base_url = os.getenv("LANGFUSE_BASE_URL", "")

print("LANGFUSE DIAGNOSTICS")
print("--------------------")

print("Public key prefix:", public_key[:5])
print("Secret key prefix:", secret_key[:5])
print("Public key present:", bool(public_key))
print("Secret key present:", bool(secret_key))
print("Base URL:", base_url)

if not public_key.startswith("pk-lf-"):
    print("WARNING: Check public key format")

if not secret_key.startswith("sk-lf-"):
    print("WARNING: Check secret key format")

if not base_url:
    print("WARNING: Base URL is missing")

if public_key and secret_key and base_url:
    from langfuse import Langfuse

    client = Langfuse(
        public_key=public_key,
        secret_key=secret_key,
        base_url=base_url
    )

    try:
        result = client.auth_check()
        print("Authentication:", result)

    except Exception as error:
        print("Authentication error:", error)

    finally:
        client.flush()
