# POST (Create)

import requests
import time

url = "https://gorest.co.in/public/v2/users"

api_token = "5ad5740ce36f0904e1124bc7bfa2955559ea975832235c6ba9759af16a37c456"

headers = {
    "Authorization": f"Bearer {api_token}",
    "Content-Type": "application/json"
}

unique_email = f"satish.{int(time.time())}@automation.com"

payload = {
    "name": "Satish Kumar",
    "email": unique_email,
    "gender": "male",
    "status": "active"
}

response = requests.post(url, headers=headers, json=payload)

print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.text}")

assert response.status_code == 201