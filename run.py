import random
import requests
import os

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

poems = [
    {
        "title": "If—",
        "author": "Rudyard Kipling",
        "text": "If you can keep your head when all about you are losing theirs..."
    },
    {
        "title": "To Autumn",
        "author": "John Keats",
        "text": "Season of mists and mellow fruitfulness..."
    },
    {
        "title": "Hope is the thing with feathers",
        "author": "Emily Dickinson",
        "text": "Hope is the thing with feathers that perches in the soul..."
    }
]

poem = random.choice(poems)

message = f"""📜 {poem['title']} — {poem['author']}

{poem['text']}
"""

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

requests.post(url, json={
    "chat_id": CHAT_ID,
    "text": message
})
