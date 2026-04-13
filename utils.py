import requests
from dotenv import load_dotenv
import os
import json

load_dotenv()

def get_access_token():
    tenant = os.getenv("TENANT")
    domain = os.getenv("DOMAIN")
    client_id = os.getenv("CLIENT_ID")
    client_secret = os.getenv("CLIENT_SECRET")

    if not tenant or not domain or not client_id or not client_secret:
        raise ValueError("TENANT, DOMAIN, CLIENT_ID, CLIENT_SECRET must be set in .env")

    token_url = f"https://{tenant}.api.{domain}.com/oauth/token"

    resp = requests.post(
        token_url,
        data={"grant_type": "client_credentials"},
        auth=(client_id, client_secret),
        headers={"Accept": "application/json"},
        timeout=30,
    )
    if resp.status_code != 200:
        raise RuntimeError(f"Token request failed: {resp.status_code} {resp.text}")

    token_data = resp.json()
    access_token = token_data.get("access_token")
    if not access_token:
        raise RuntimeError("access_token missing in token response")
    return access_token



def get_request_approvals_list(access_token):
    # Load environment variables
    url = os.getenv("API_URL")
    
    if not url or not access_token:
        raise ValueError("API_URL and ACCESS_TOKEN must be set in environment variables")
    
    # Set up headers
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {access_token}"
    }
    
    # Make the GET request
    response = requests.get(url, headers=headers)
    
    # Check if the request was successful
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        raise Exception(f"Error: {response.status_code} - {response.text}")
    
def close_request_approval(access_token, approval_id):
    url = f"{os.getenv('API_URL1')}"
    
    if not url or not access_token:
        raise ValueError("API_URL and ACCESS_TOKEN must be set in environment variables")
    
    payload = json.dumps({
    "accessRequestIds": [
        approval_id
  ],
  "executionStatus": "Terminated",
  "completionStatus": "Failure",
  "message": "This request has been closed by IAM Ops Team due to being older than the 30 days."
})
    headers = {
  'Content-Type': 'application/json',
  'Accept': 'application/json',
  'Authorization': f"Bearer {access_token}"
    }
    
    
    
    response = requests.post(url, headers=headers,data=payload)
    
    if response.status_code == 202:
        return response.json()
    else:
        raise Exception(f"Error: {response.status_code} - {response.text}")
    


    