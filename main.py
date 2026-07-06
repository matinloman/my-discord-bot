import discord
from discord.ext import commands
import random
from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "I am alive!"

def run_server():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run_server)
    t.start()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

truth_questions = [
    "What is the biggest lie you have ever told your parents?",
    "What is the weirdest fear you have?",
    "If you could swap places with anyone in this server for a day, who would it be?",
    "Have you ever secretly done something you deeply regret?",
    "What is the worst mistake you've made in front of your crush?",
    "If you woke up invisible tomorrow, what is the first thing you would do?"
]

dare_questions = [
    "Change your Discord profile picture to a funny meme for 24 hours!",
    "Send a random romantic poem to a member of the server you don't know well.",
    "Change your Discord nickname to 'I am a Potato' for the rest of the day!🥔",
    "Send a 5-second voice note in the general chat making an animal sound.",
    "Post the last photo from your gallery without any context in the chat.",
    "Change your Discord bio to: 'Manager of the chaos squad!'"
]

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f'🚀 Bot {bot.user} is online!')

@bot.tree.command(name="truth", description="Get a random truth question")
async def get_truth(interaction: discord.Interaction):
    question = random.choice(truth_questions)
    embed = discord.Embed(title="🤔 Truth", description=f"**{question}**\n\n{interaction.user.mention}, tell the truth!", color=discord.Color.blue())
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="dare", description="Get a random dare challenge")
async def get_dare(interaction: discord.Interaction):
    question = random.choice(dare_questions)
    embed = discord.Embed(title="🔥 Dare", description=f"**{question}**\n\n{interaction.user.mention}, let's see how brave you are!", color=discord.Color.red())
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="tod", description="Random Truth or Dare")
async def get_tod(interaction: discord.Interaction):
    mode = random.choice(["Truth 🤔", "Dare 🔥"])
    question = random.choice(truth_questions if mode == "Truth 🤔" else dare_questions)
    color = discord.Color.blue() if mode == "Truth 🤔" else discord.Color.red()
    embed = discord.Embed(title=f"🎲 Random Challenge: {mode}", description=f"**{question}**\n\nIt's your turn, {interaction.user.mention}!", color=color)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="help", description="How to play")
async def help_command(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🎮 Truth or Dare Bot Guide",
        description="🔹 `/truth` : Get a random truth question.\n🔸 `/dare` : Get a random dare challenge.\n🎲 `/tod` : Random Truth or Dare!",
        color=discord.Color.gold()
    )
    await interaction.response.send_message(embed=embed)

keep_alive()
bot.run('YOUR_TOKEN_HERE')