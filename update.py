# PUT (Update)

import requests
import time

url = "https://gorest.co.in/public/v2/users/8461553"

api_token = "5ad5740ce36f0904e1124bc7bfa2955559ea975832235c6ba9759af16a37c456"

headers = {
    "Authorization": f"Bearer {api_token}",
    "Content-Type": "application/json"
}

unique_email = f"satish.{int(time.time())}@automation.com"

payload = {
    "name": "Satish Kumar S",
    "email": unique_email,
    "gender": "male",
    "status": "active"
}

response = requests.put(url, headers=headers, json=payload)

print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.text}")

assert response.status_code == 200