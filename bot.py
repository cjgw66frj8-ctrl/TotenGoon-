import os
import random

import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN", "HIER_DEIN_BOT_TOKEN_EINFUEGEN")

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)


@tree.command(name="ping", description="Zeigt die Reaktionszeit des Bots")
async def ping(interaction: discord.Interaction):
    ms = round(client.latency * 1000)
    await interaction.response.send_message(f"Pong! 🏓 {ms} ms")


@tree.command(name="hallo", description="Der Bot begrüßt dich")
async def hallo(interaction: discord.Interaction):
    await interaction.response.send_message(f"Hallo {interaction.user.mention}! 👋")


STAEDTE = ["Kartoffelhausen", "Nudelsuppen-Dorf", "Unter-dem-Sofa", "Kleinkleckersdorf", "Pizzaburg"]
STANDORTE = ["Klo", "Kühlschrank", "Hinter der Couch", "Im Wäschekorb", "Auf dem Mond"]
HOBBYS = ["Socken sortieren", "Wolken anstarren", "Nudeln zählen", "Mit Enten diskutieren"]
HANDYS = ["Bananenphone 3000", "Toaster Pro Max", "Nokia aus Pudding"]


@tree.command(name="dox", description="Fake-Dox mit komplett erfundenen Fun-Daten (Spaß!)")
@app_commands.describe(person="Wen willst du 'doxen'?")
async def dox(interaction: discord.Interaction, person: discord.Member):
    text = (
        f"🕵️ **FAKE-DOX von {person.display_name}** (alles erfunden!)\n"
        f"Name: {person.display_name}\n"
        f"Stadt: {random.choice(STAEDTE)}\n"
        f"Standort: {random.choice(STANDORTE)}\n"
        f"Alter: {random.randint(3, 99)}\n"
        f"Handy: {random.choice(HANDYS)}\n"
        f"Hobby: {random.choice(HOBBYS)}\n"
        f"IP: 999.999.999.999"
    )
    await interaction.response.send_message(text)


@tree.command(name="avatar", description="Zeigt das Profilbild einer Person")
@app_commands.describe(person="Von wem soll das Profilbild angezeigt werden? (leer = du selbst)")
async def avatar(interaction: discord.Interaction, person: discord.Member = None):
    person = person or interaction.user
    embed = discord.Embed(title=f"Avatar von {person.display_name}")
    embed.set_image(url=person.display_avatar.url)
    await interaction.response.send_message(embed=embed)


@tree.command(name="say", description="Der Bot schreibt eine Nachricht (anonym)")
@app_commands.describe(text="Was soll der Bot sagen?")
async def say(interaction: discord.Interaction, text: str):
    # Log nur für dich als Bot-Besitzer (erscheint in der Konsole)
    print(f"[SAY] {interaction.user} ({interaction.user.id}) in #{interaction.channel}: {text}")
    # Nur der Absender sieht diese Bestätigung
    await interaction.response.send_message("Gesendet ✅", ephemeral=True)
    # Die eigentliche Nachricht kommt vom Bot, ohne Hinweis auf den Absender
    await interaction.channel.send(
        text,
        allowed_mentions=discord.AllowedMentions(everyone=False, roles=False),
    )


@client.event
async def on_ready():
    await tree.sync()
    print(f"Eingeloggt als {client.user}")


client.run(TOKEN)
