def process_payload(data):
    # BUG: accesses "state" directly but the test passes "status"
    return f"Processed: {data['state']}"
