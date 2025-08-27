import os
from dotenv import load_dotenv
import discord
from discord.ext import commands
from dataclasses import dataclass
import ic
import defe
import watch
import sile

load_dotenv()

# Keys
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

# ID of channel the bot will be active in
CHANNEL_ID = int(os.getenv("ANNOUNCEMENTS_CHANNEL_ID"))

@dataclass
class Run:
    is_active: bool = False
    character = None
    build = None
    dict = None
    deck = None

bot = commands.Bot(command_prefix="$$", intents = discord.Intents.all())
run = Run()

@bot.event
async def on_ready():
    print("Hello! Your Slay The Spire Assistant is ready to assist!")
    channel = bot.get_channel(CHANNEL_ID)
    await channel.send("CAW CAAW! Your Slay The Spire Assistant is ready to assist!")
    
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    if message.content.lower() == 'defect':
        await message.add_reaction('\U0001F922')
        
    await bot.process_commands(message)
    
@bot.command()
async def newrun(ctx):
    if run.is_active:
        await ctx.send("CAW CAAW! End this run first! (Use the command $$endrun)")
        return
    
    run.is_active = True
    await ctx.send("CAW CAAW! Tell me what character you're playing!\n($$*charactername*)")

@bot.command()
async def ironclad(ctx):
    if run.character == None and run.is_active:
        await ctx.send("CAW CAAW! You have selected the Ironclad\nPlease select one of the following builds ($$build *buildname*):\n- strength\n- block")
        run.character = "Ironclad"
        run.dict = ic.ironclad_cards
        run.deck = ic.starter_deck
        return
    
    if not run.is_active:
        await ctx.send("CAW CAAW! Must start a new run first! (Use the command $$newrun)")
        return
    
    await ctx.send("CAW CAAW! Another character is currently in use! (%s)" % run.character)
    
@bot.command()
async def defect(ctx):
    if run.character == None and run.is_active:
        await ctx.send("CAW CAAW! You have selected the Defect\nPlease select one of the following builds ($$build *buildname*):\n- focus\n- frost\n- lightning\n- dark")
        run.character = "Defect"
        run.dict = defe.defect_cards
        run.deck = defe.starter_deck
        return
    
    if not run.is_active:
        await ctx.send("CAW CAAW! Must start a new run first! (Use the command $$newrun)")
        return
    
    await ctx.send("CAW CAAW! Another character is currently in use! (%s)" % run.character)
    
@bot.command()
async def silent(ctx):
    if run.character == None and run.is_active:
        await ctx.send("CAW CAAW! You have selected the Silent\nPlease select one of the following builds ($$build *buildname*):\n- poison\n- shiv")
        run.character = "Silent"
        run.dict = sile.silent_cards
        run.deck = sile.starter_deck
        return
    
    if not run.is_active:
        await ctx.send("CAW CAAW! Must start a new run first! (Use the command $$newrun)")
        return
    
    await ctx.send("CAW CAAW! Another character is currently in use! (%s)" % run.character)
    
@bot.command()
async def watcher(ctx):
    if run.character == None and run.is_active:
        await ctx.send("CAW CAAW! You have selected the Watcher\nPlease select one of the following builds ($$build *buildname*):\n- stance\n- mantra")
        run.character = "Watcher"
        run.dict = watch.watcher_cards
        run.deck = watch.starter_deck
        return
    
    if not run.is_active:
        await ctx.send("CAW CAAW! Must start a new run first! (Use the command $$newrun)")
        return
    
    await ctx.send("CAW CAAW! Another character is currently in use! (%s)" % run.character)
    
@bot.command()
async def build(ctx, choice):
    if not run.character == None and run.build == None:
        choice = choice.lower()
        if choice == "strength" and run.character == "Ironclad":
            run.build = choice
        if choice == "block" and run.character == "Ironclad":
            run.build = choice
        if choice == "stance" and run.character == "Watcher":
            run.build = choice
        if choice == "mantra" and run.character == "Watcher":
            run.build = choice
        if choice == "poison" and run.character == "Silent":
            run.build = choice
        if choice == "shiv" and run.character == "Silent":
            run.build = choice
        if choice == "focus" and run.character == "Defect":
            run.build = choice
        if choice == "frost" and run.character == "Defect":
            run.build = choice
        if choice == "lightning" and run.character == "Defect":
            run.build = choice
        if choice == "dark" and run.character == "Defect":
            run.build = choice
        if not run.build == None:
            await ctx.send(f"CAW CAAW! A {choice} build...")
            await ctx.send("CAW CAAW! Anytime you are stuck on which cards to add to your deck, simply use $$choose *first word of card name* (just put spaces between the card names)")

        else:
            await ctx.send("CAW CAAW! Can't do that! " + choice)
        return
    
    await ctx.send("CAW CAAW! Something went wrong when trying to select a %s build! \n(Likely not an option for this character, or maybe the build type doesnt exist!)" % choice)

@bot.command()
async def info(ctx, name):
    if not run.dict == None:
        name = name.lower().capitalize()
        card = search(name)
        if card:
            c1 = getattr(card, run.build)
            await ctx.send(f"CAW CAAW! The Card *{name}* has a {run.build} importance of: {c1}!")
        else:
            await ctx.send(f"CAW CAAW! {name}... never heard of that one before!")
        return
    
    await ctx.send("CAW CAAW! You must have a character selected to use this feature!")
    
@bot.command()
async def choose(ctx, *args):
    max = None
    for name in args:
        name = name.lower().capitalize()
        card = search(name)
        if not card:
            await ctx.send(f"CAW CAAW! The card *{name}* doesn't exist!")
            return
        else:
            if max == None:
                max = name
            else:
                c1 = getattr(card, run.build)
                m = getattr(run.dict[max], run.build)
                if (c1 > m and card.maximum > 0) or run.dict[max].maximum < 1:
                    max = name
                elif c1 == m and card.maximum > 0:
                    if tiebreak(name,max) == True:
                        max = name
                    elif tiebreak(name,max) == "Tie":
                        await ctx.send(f"({max} and {name} are equally useful to your build as of right now)")
                        
    await ctx.send(f"CAW CAAW! I recommend you pick {max} for a {run.build} build!")

    
@bot.command()
async def add(ctx, name):
    if not run.dict == None:
        name = name.lower().capitalize()
        card = search(name)
        if card:
            if not dupeCheck(name):
                run.deck[name] = 1
                await ctx.send(f"CAW CAAW! *{name}* has been added to your deck!")
            else:
                run.deck[name] += 1
                await ctx.send(f"CAW CAAW! Another *{name}* has been added to your deck!")
            run.dict[name].maximum -=1  
        else:
            await ctx.send(f"CAW CAAW! {name}... never heard of that one before!")
        return
    
    await ctx.send("CAW CAAW! Must have a character selected before using this command!")
    
@bot.command()
async def remove(ctx, name):
    if run.is_active:
        name = name.lower().capitalize()
        card = deckSearch(name)
        if card:
            if card > 1:
                run.deck[name] -= 1
                await ctx.send(f"CAW CAAW! A *{name}* has been removed from your deck!")
            else:
                del run.deck[name]
                await ctx.send(f"CAW CAAW! *{name}* has been removed from your deck!")
            run.dict[name].maximum +=1  
        else:
            await ctx.send(f"CAW CAAW! Your deck does not contain {name}")
        return
    
    await ctx.send("CAW CAAW! Must have an active deck to use this command!")
    
@bot.command()
async def deck(ctx):
    await ctx.send(f"CAW CAAW! {run.deck}")
    
    
    
@bot.command()
async def endrun(ctx):
    if run.is_active:
        await ctx.send("CAW CAAW! Resetting run information")
        run.is_active = False
        run.character = None
        run.build = None
        run.dict = None
        run.deck = None
        return
    
    await ctx.send("CAW CAAW! There is no run currently happening")

def tiebreak(name, max):
    card1 = search(name)
    card2 = search(max)
    if card1.maximum > card2.maximum:
        return True
    elif card1.maximum == card2.maximum:
        return "Tie"
    else:
        return False
    
def search(name):
    return run.dict.get(name)

def deckSearch(name):
    return run.deck.get(name)

def dupeCheck(name):
    return run.deck.get(name)

bot.run(DISCORD_TOKEN) # This function is required to actually RUN the bot