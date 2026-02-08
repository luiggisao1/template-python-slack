import os
import random
import requests
url = 'http://localhost:8000'

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

# This sample slack application uses SocketMode
# For the companion getting started setup guide,
# see: https://docs.slack.dev/tools/bolt-python/getting-started

# Initializes your app with your bot token
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))
print("=== Environment Variables ===")
print(f"SLACK_BOT_TOKEN: {os.environ.get('SLACK_BOT_TOKEN')}")
print(f"SLACK_APP_TOKEN: {os.environ.get('SLACK_APP_TOKEN')}")
print("==============================")


# Listens to incoming messages that contain "hello"
@app.message("hello")
def message_hello(message, say):
    print("=== Message Hello ===")
    print(f"Message: {message}")
    payload = {
        "channel": message["channel"],
        "user": message["user"],
        "text": message.get("text", ""),
        "ts": message["ts"],
        "thread_ts": message.get("thread_ts") # Optional
    }
    response = requests.post(f"{url}/message", json=payload)
    # Check the status code (200 means success)
    if response.status_code == 200:
        print("Request successful!")
        print(response.json())
        # You can also access raw text/HTML content
        # print(response.text) 
    else:
        print(f"Request failed with status code: {response.status_code}")
    # say() sends a message to the channel where the event was triggered
    say(
        blocks=[
            {
                "type": "section",
                "text": {"type": "mrkdwn", "text": f"Hey there <@{message['user']}>!"},
                "accessory": {
                    "type": "button",
                    "text": {"type": "plain_text", "text": "Click Me"},
                    "action_id": "button_click",
                },
            }
        ],
        text=f"Hey there <@{message['user']}>!",
    )


@app.message("goodbye")
def message_goodbye(say):
    responses = ["Adios", "Au revoir", "Farewell"]
    parting = random.choice(responses)
    say(f"{parting}!")

@app.action("button_click")
def action_button_click(body, ack, say):
    # Acknowledge the action
    ack()
    say(f"<@{body['user']['id']}> clicked the button")

@app.message("message")
def handle_message_events(message, say):
    say(f"<@{message['user']}> sent a message")

# Start your app
if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()

