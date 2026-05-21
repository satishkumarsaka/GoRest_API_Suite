# DELETE (Delete)

import requests

url = "https://gorest.co.in/public/v2/users/8461553"

headers = {"Authorization": "Bearer 5ad5740ce36f0904e1124bc7bfa2955559ea975832235c6ba9759af16a37c456"}

response = requests.delete(url, headers=headers)

print(response.status_code)

assert response.status_code == 204