import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def saludo(ctx,nombre:str): #str -> string ; texto
    await ctx.send(f"Hola {nombre} bienvenido a mi servidor")

@bot.command()
async def saludar(ctx):
    await ctx.send(f"Hola {ctx.author.mention} bienvenido")

@bot.command()
async def suma(ctx,numero1:int,numero2:int):
    await ctx.send(f"La suma es: {numero1 + numero2}")
bot.run("jsdjsdj")
