import requests
import serial

from pathlib import Path
from pypresence import Client
from pypresence.exceptions import PyPresenceException

from discord_secrets import CLIENT_ID, CLIENT_SECRET

client = Client(CLIENT_ID)
client.start()

TOKEN_FILE = Path(__file__).parent / "discord_token.txt"

def get_new_token():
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
    token = response.json()["access_token"]
    TOKEN_FILE.write_text(token)
    return token

try:
    client.authenticate(TOKEN_FILE.read_text())
except (FileNotFoundError, PyPresenceException):
    client.authenticate(get_new_token())

settings = client.get_voice_settings()["data"]
print("Muted:", settings["mute"], "Deafened:", settings["deaf"])

port = serial.Serial("/dev/ttyACM1")

while True:
    command = port.readline().decode().strip()
    settings = client.get_voice_settings()["data"]

    if command == "deafen":
        client.set_voice_settings(deaf=not settings["deaf"])
    elif command == "mute":
        if settings["mute"] or settings["deaf"]:
            client.set_voice_settings(mute=False)
            client.set_voice_settings(deaf=False)
        else:
            client.set_voice_settings(mute=True)
