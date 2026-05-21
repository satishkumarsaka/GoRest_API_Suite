# GET (Read)

import requests

url = "https://httpbin.org/get"

headers = {
    "Content-Type": "application/json",
    "User-Agent": "Satish-QA-Automation"
}

response = requests.get(url, headers=headers)

print(response.status_code)
print(response.text)

json_data = response.json()

assert response.status_code == 200
assert json_data['headers']['User-Agent'] == "Satish-QA-Automation"