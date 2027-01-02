import requests
import serial
import time

import obsws_python as obs

from pathlib import Path
from pypresence import Client
from pypresence.exceptions import ServerError

from discord_secrets import CLIENT_ID, CLIENT_SECRET, OBS_PASSWORD

TOKEN_FILE = Path(__file__).parent / "discord_token.txt"
PORT = "/dev/ttyACM1"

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

client = None

def connect_discord():
    global client
    client = Client(CLIENT_ID)
    client.start()

    try:
        client.authenticate(TOKEN_FILE.read_text())
    except (FileNotFoundError, ServerError):
        client.authenticate(get_new_token())

def handle_discord(command):
    global client

    # second attempt reconnects if the old connection has died
    for attempt in range(2):
        try:
            if client is None:
                connect_discord()

            settings = client.get_voice_settings()["data"]

            if command == "deafen":
                client.set_voice_settings(deaf=not settings["deaf"])
            elif settings["mute"] or settings["deaf"]:
                client.set_voice_settings(mute=False)
                client.set_voice_settings(deaf=False)
            else:
                client.set_voice_settings(mute=True)

            return
        except Exception as error:
            client = None

            if attempt == 1:
                print("Discord failed:", error)

def read_commands():
    waiting = False

    while True:
        try:
            with serial.Serial(PORT) as port:
                print("Connected to", PORT)
                waiting = False

                while True:
                    yield port.readline().decode(errors="ignore").strip()
        except serial.SerialException:
            if not waiting:
                print("Waiting for the mince pad...")
                waiting = True

            time.sleep(2)

def handle_obs(command):
    try:
        cl = obs.ReqClient(host="localhost", port=4455, password=OBS_PASSWORD, timeout=3)

        if command == "record":
            cl.toggle_record()
        else:
            scenes = cl.get_scene_list()
            names = [scene["sceneName"] for scene in scenes.scenes]
            current = names.index(scenes.current_program_scene_name)
            # OBS sends the list bottom-first, so -1 moves down
            cl.set_current_program_scene(names[(current - 1) % len(names)])

        cl.disconnect()
    except Exception as error:
        print("OBS failed:", error)



# for command in iter(lambda: input("> "), "q"):
for command in read_commands():
    if command in ("mute", "deafen"):
        handle_discord(command)

    elif command in ("record", "scene"):
        handle_obs(command)
