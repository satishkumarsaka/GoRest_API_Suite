import time
import requests

def test_e2e_flow(api_config):
    base_url = api_config["base_url"]
    headers = api_config["headers"]

    # 1. Create (POST)

    print("\n---1. Creating User---")

    unique_email = f"satish.{int(time.time())}@automation.com"
    payload = {
        "name": "Satish Kumar",
        "email": unique_email,
        "gender": "male",
        "status": "active"
    }

    post_response = requests.post(base_url, headers=headers, json=payload)

    print(post_response.status_code)
    assert post_response.status_code == 201

    user_id = post_response.json()['id']
    print(f"User {user_id} has been generated")

    # 2. Update (PUT)

    print("\n---2. Updating User---")

    dynamic_url = f"{base_url}/{user_id}"
    update_payload = {
        "name": "Satish Kumar S",
        "email": unique_email,
        "gender": "male",
        "status": "active"
    }

    put_response = requests.put(dynamic_url, headers=headers, json=update_payload)

    print(put_response.status_code)
    assert put_response.status_code == 200

    print(f"User {user_id} has been updated")

    # 3. Delete (DELETE)

    print("\n---3. Deleting User---")

    delete_headers = {"Authorization": headers["Authorization"]}

    delete_response = requests.delete(dynamic_url, headers=delete_headers)

    print(delete_response.status_code)
    assert delete_response.status_code == 204

    print(f"User {user_id} has been deleted")