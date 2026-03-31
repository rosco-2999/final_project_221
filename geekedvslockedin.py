import requests

CLIENT_ID = "auzhmz1dl8nf4uaeqnsfyqmdm674z7"
CLIENT_SECRET = "syxI941hmruhwck3a6j9nt7unmgrwi"

def get_access_token():
    url = "https://id.twitch.tv/oauth2/token"
    
    params = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "grant_type": "client_credentials"
    }

    response = requests.post(url, params=params)
    data = response.json()
    
    return data["access_token"]

access_token = get_access_token()
print("Access Token:", access_token)