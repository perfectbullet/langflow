import os

import requests

url = "http://192.168.100.230:7860/api/v2/workflows"
payload = {
    "flow_id": "4ea84ee6-e87c-47d9-9710-0ba2a6802ea5",
    "input_value": "Hello, how are you?"
}
headers = {
    "Content-Type": "application/json",
    "x-api-key": os.environ["LANGFLOW_API_KEY"],
}

response = requests.post(url, json=payload, headers=headers)
response.raise_for_status()
result = response.json()

# The text reply is in output.text:
print(result["output"]["text"])