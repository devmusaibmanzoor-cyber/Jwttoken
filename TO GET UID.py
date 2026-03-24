import requests

def checar_access_token(access_token):
    url = "https://prod-api.reward.ff.garena.com/redemption/api/auth/inspect_token/"
    headers = {
        "authority": "prod-api.reward.ff.garena.com",
        "method": "GET",
        "path": "/redemption/api/auth/inspect_token/",
        "scheme": "https",
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate, br",
        "accept-language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
        "access-token": access_token,
        "cookie": "_gid=GA1.2.444482899.1724033242; _ga_XB5PSHEQB4=GS1.1.1724040177.1.1.1724040732.0.0.0; token_session=cb73a97aaef2f1c7fd138757dc28a08f92904b1062e66c; _ga_KE3SY7MRSD=GS1.1.1724041788.0.0.1724041788.0; _ga_RF9R6YT614=GS1.1.1724041788.0.0.1724041788.0; _ga=GA1.1.1843180339.1724033241; apple_state_key=817771465df611ef8ab00ac8aa985783; _ga_G8QGMJPWWV=GS1.1.1724049483.1.1.1724049880.0.0; datadome=HBTqAUPVsbBJaOLirZCUkN3rXjf4gRnrZcNlw2WXTg7bn083SPey8X~ffVwr7qhtg8154634Ee9qq4bCkizBuiMZ3Qtqyf3Isxmsz6GTH_b6LMCKWF4Uea_HSPk;",
        "origin": "https://reward.ff.garena.com",
        "referer": "https://reward.ff.garena.com/",
        "sec-ch-ua": '"Not.A/Brand";v="99", "Chromium";v="124"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Android"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    }

    try:
        resposta = requests.get(url, headers=headers)
        resposta.raise_for_status() 
        return resposta.json()
    except requests.exceptions.RequestException as erro:
        print("Erro ao verificar o access token, verifique ele antes de tentar novamente, por favor!:", erro)
        raise


access_token = "6794e268ba564485174a5ae124490ebd411b59218f36ad5eb023e5dfaad6963a"
try:
    resultado = checar_access_token(access_token)
    print("Resultado da verificação do token:", resultado)
except Exception as erro:
    print("Erro:", erro)