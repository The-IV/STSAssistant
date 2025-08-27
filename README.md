# Spire-Assistant
 This is a discord text bot built in Python that can help players new to Slay The Spire make it further in their unseeded runs. To use the bot, follow the instructions below.

Requirements:
- Python 3.8+ (https://www.python.org/downloads/)
- A Discord Developer account (https://discord.com/developers)
- A Discord Bot Application & Token

Setup:
1. Clone the Repo: 
    - git clone https://github.com/your-username/your-repo-name.git
    - cd your-repo-name

2. Install Dependencies:
    - Open your cmd with administrator privileges
    - Run the following command:
        - pip install python-dotenv discord.py

3. Create a .env File:
    - Open ".env.example" to see what variables are required.
        - You can open it in any text editor
    - To create the .env file:
        - Create a blank text (.txt) file and fill it out following the .env.example
        - When saving the file, set the type to all files and name the file: ".env" (Be sure to save the file in the root folder of the bot)
    - Make a new application (bot) in the Discord Developer Portal: https://discord.com/developers/applications
    - Copy your bot token from the Discord Developer Portal and paste it into your .env file
    - Toggle required Intents:
        - Navigate to your discord bot (https://discord.com/developers/applications)
        - Navigate to the "Bot" tab under settings
        - Scroll down until you see "Privileged gateway intents"
        - Toggle all three intents on
    - Activate Discord Developer mode in your Discord app:
        - Open your Discord Client
        - App Settings >> Advanced >> Developer Mode (Turn on)
    - To find your desired channel ID right click a text-channel and click: "Copy Channel ID" and then paste it into your .env file.

4. - Invite the bot to your Discord: 
    - Navigate to your discord bot (https://discord.com/developers/applications)
    - Navigate to the "OAuth2" tab
    - Click "bot" under scopes
    - Select required permissions and generate the invite (Read messages, Send messages, and React to messages)

5. Run the Bot:
    - Right click the root folder of your bot and "Copy as path"
    - Open your cmd and enter:
        - cd (path here)
    - Run the following command: 
        - python main.py

FYI: 
- If you need a list of commands, type: $$help
- To begin a new run, type: $$newrun
