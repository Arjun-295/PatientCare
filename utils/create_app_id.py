import asyncio
import uuid

def generate_app_id()->str:
    return f"APT-{uuid.uuid4().hex[:6]}"
