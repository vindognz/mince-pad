import requests
from pypresence import Client

from discord_secrets import CLIENT_ID, CLIENT_SECRET

client = Client(CLIENT_ID)
client.start()

# makes Discord pop up an "Authorize" window
auth = client.authorize(CLIENT_ID, ["rpc", "rpc.voice.read", "rpc.voice.write"])

response = requests.post(
    "https://discord.com/api/oauth2/token",
    data={
        "grant_type": "authorization_code",
        "code": auth["data"]["code"],
        "redirect_uri": "http://localhost",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
    },
    timeout=10,
)
response.raise_for_status()

client.authenticate(response.json()["access_token"])

settings = client.get_voice_settings()["data"]
print("Muted:", settings["mute"], "Deafened:", settings["deaf"])

client.close()