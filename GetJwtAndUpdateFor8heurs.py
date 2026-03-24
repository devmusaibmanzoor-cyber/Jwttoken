import httpx
import time
from threading import Thread
jwt_token = None
def get_jwt_token():
    global jwt_token
    url = "use your api"
    try:
        response = httpx.get(url)
        if response.status_code == 200:
            data = response.json()
            if data['status'] == 'success':
                jwt_token = data['token']
                print("JWT Token updated successfully.")
            else:
                print("Failed to get JWT token: Status is not success.")
        else:
            print(f"Failed to get JWT token: HTTP {response.status_code}")
    except httpx.RequestError as e:
        print(f"Request error: {e}")
def token_updater():
    while True:
        get_jwt_token()
        time.sleep(8 * 3600)
token_thread = Thread(target=token_updater, daemon=True)
token_thread.start()
