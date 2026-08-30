from flask import Flask, request
import requests
import json
import os

DISCORD_URL = "https://discord.com/api/v10/channels/1150521978952896636/messages"
DISCORD_HEADERS = {
    "Authorization": os.environ["DISCORD_TOKEN"]
}

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def request_router():
    if request.method == "POST":
        ''' message payload structure
        {
          "msg": msg here
        }
        '''
        requests.post(DISCORD_URL, json=request.get_json(), headers=DISCORD_HEADERS)
        return json.dumps({"status": "done"})
    else:
        dummy_msg = {"content": "asdfasdfasd"}
        requests.post(DISCORD_URL, json=dummy_msg, headers=DISCORD_HEADERS)
        return json.dumps({"status": "done"})
