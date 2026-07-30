from src.app import process_payload

def test_process_payload():
    # This will fail with KeyError: 'state' on the broken app.py
    assert process_payload({'status': 'active'}) == 'Processed: active'
