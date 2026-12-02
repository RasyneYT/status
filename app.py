import os
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread
from dotenv import load_dotenv

# Charge les variables du fichier .env si présent (en local)
load_dotenv()

# --- Mini serveur web pour maintenir le service actif ---
app = Flask('')

@app.route('/')
def home():
    return "Le service de statut Discord est actif 24/24 !"

def run():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.start()

# --- Configuration du bot et du statut ---
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Connecté en tant que {bot.user}")
    activity = discord.Game(name="Exploring the forest")
    await bot.change_presence(status=discord.Status.online, activity=activity)

# Lancement du serveur web et du bot Discord
keep_alive()
bot.run(os.environ.get("TOKEN"))