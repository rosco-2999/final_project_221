import requests
'''
import tkinter as tk

root = tk.Tk()
root.title("test")
root.geometry("500x500")
label = tk.Label(root, text = "okkkkk what is up bro lol my name is tkinter and stuff like that or whatever 2018 if i dont get seen imma drink some bleach")
label.place(x = 0, y = 40)
root.mainloop()
'''

CLIENT_ID = "auzhmz1dl8nf4uaeqnsfyqmdm674z7"
CLIENT_SECRET = "syxl941hmruhwck3a6j9nt7unmgrwi"

def get_access_token():
    url = "https://id.twitch.tv/oauth2/token"
    
    params = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "grant_type": "client_credentials"
    }

    response = requests.post(url, params=params)
    data = response.json()
    
    return data

print(get_access_token())

access_token = get_access_token()['access_token']
print("Access Token:", access_token)

def search_games(access_token):
    url = "https://api.igdb.com/v4/games"

    headers = {
        "Client-ID": CLIENT_ID,
        "Authorization": f"Bearer {access_token}",
    }

    # IGDB uses a query language in the body
    body = 'search "Fear And Hunger"; fields name, rating, summary; limit 5;'

    response = requests.post(url, headers=headers, data=body)

    return response.json()

games = search_games(access_token)

for game in games:
    print(game["name"]);
    print(game["summary"])