import requests
# import tkinter as tk
# from PIL import Image, ImageTk
# from io import BytesIO
'''
root = tk.Tk()
root.geometry("500x600")

games = search_games()

if games and "cover" in games[0]:
    image_id = games[0]["cover"]["image_id"]
    img_url = get_image_url(image_id)

    photo = load_image_from_url(img_url)

    label_img = tk.Label(root, image=photo)
    label_img.image = photo  # prevent garbage collection
    label_img.pack()

    label_text = tk.Label(root, text=games[0]["name"], wraplength=400)
    label_text.pack()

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
    body = 'search "Fear And Hunger"; fields name, summary, cover.image_id; limit 1;'

    response = requests.post(url, headers=headers, data=body)

    return response.json()

'''
def get_image_url(image_id):
    return f"https://images.igdb.com/igdb/image/upload/t_cover_big/{image_id}.jpg"

def load_image_from_url(url):
    response = requests.get(url)
    img_data = response.content

    image = Image.open(BytesIO(img_data))
    return ImageTk.PhotoImage(image)
'''
games = search_games(access_token)

for game in games:
    print(game["name"]);
    print(game["summary"])