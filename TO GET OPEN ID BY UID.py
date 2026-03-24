import requests
import json

def check_account(account_uid, datadome=None):
    if not account_uid:
        return {"error": "error account_uid"}

    if not datadome:
        datadome = "HfMB_IAV7n1ukAwspLFKxECKCRG29zGP1MIHyEet5_uPyo2hyIfNOwUkUseVibwwpLamoRBFB6ZldreSo_0qa5Piv3f~qJd_0n0PrR8oZWGCaNafifAyAAMIh1KRfbzc"

    headers = {
        "User-Agent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36",
        "Accept": "application/json",
        "Content-Type": "application/json",
        "sec-ch-ua": '"Not-A.Brand";v="99", "Chromium";v="124"',
        "x-datadome-clientid": datadome,
        "sec-ch-ua-mobile": "?1",
        "sec-ch-ua-platform": '"Android"',
        "Origin": "https://napthe.vn",
        "Sec-Fetch-Site": "same-origin",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Dest": "empty",
        "Referer": "https://napthe.vn/app/100067/idlogin",
        "Accept-Language": "vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5",
        "Cookie": "source=mb; mspid2=1a8665f2a24f5f5e310f181cca289f15"
    }

    payload = {
        "app_id": 100067,
        "login_id": account_uid,
        "app_server_id": 0,
        "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3",
        "client_id": "100067"
    }

    try:
        response = requests.post("https://napthe.vn/api/auth/player_id_login", headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

    if "error" in data:
        return {"error": data["error"]}

    region = data.get("region", "error")
    nickname = data.get("nickname", "error")

    nickname = json.dumps(nickname, ensure_ascii=False).strip('"')

    return {
        "region": region,
        "nickname": nickname
    }

if __name__ == "__main__":
    account_uid = input("أدخل الـ Account UID: ")
    result = check_account(account_uid)
    print(json.dumps(result, indent=4, ensure_ascii=False))