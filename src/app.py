def process_payload(data):
    status = data.get("status") or data.get("state") or "unknown"
    return f"Processed: {status}"
