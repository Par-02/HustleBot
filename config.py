import os
from dotenv import load_dotenv
import urllib.parse

load_dotenv()

TOKEN = os.getenv("DISCORD_BOT_TOKEN")

username = urllib.parse.quote_plus("parth24")
password = urllib.parse.quote_plus("Parth@2412")
MONGO_URI = f"mongodb+srv://{username}:{password}@cluster00.z6kz6.mongodb.net/?retryWrites=true&w=majority&appName=Cluster00"
DB_NAME = "DiscordBotDB"

PREFIX = "!"
