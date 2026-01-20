import json
import hmac
import hashlib
import requests
import os
from datetime import datetime, timezone


# Get variables from environment (GitHub secrets)
action_run_link = os.environ.get('ACTION_RUN_LINK', '')
email = os.environ.get('EMAIL', '')
name = os.environ.get('NAME', '')
repository_link = os.environ.get('REPOSITORY_LINK', '')
resume_link = os.environ.get('RESUME_LINK', '')
signing_secret = os.environ.get('SIGNING_SECRET', 'hello-there-from-b12')
url = os.environ.get('URL', '')


def create_submission():
    """Create and submit the application."""
    
    # Generate timestamp at runtime
    timestamp = datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z')
    
    # Create the JSON body
    data = {
        "action_run_link": action_run_link,
        "email": email,
        "name": name,
        "repository_link": repository_link,
        "resume_link": resume_link,
        "timestamp": timestamp
    }
    
    # Convert to JSON string (UTF-8 encoded)
    json_body = json.dumps(data, separators=(',', ':'))
    json_bytes = json_body.encode('utf-8')
        
    # Calculate HMAC-SHA256
    signature = hmac.new(
        signing_secret.encode('utf-8'),
        json_bytes,
        hashlib.sha256
    ).hexdigest()
    
    # Create the header
    headers = {
        'Content-Type': 'application/json',
        'X-Signature-256': f'sha256={signature}'
    }
    
    print("Submitting...")
    print(f"JSON Body: {json_body}")
    print(f"Signature: sha256={signature}")
    
    try:
        response = requests.post(url, data=json_bytes, headers=headers)
        print(f"\nResponse Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")
        return response
    
    except Exception as e:
        print(f"Error submitting: {e}")
        return None

if __name__ == "__main__":
    create_submission()
