This python script pulls a Steam users information using the Steam API.
https://developer.valvesoftware.com/wiki/Steam_Web_API

Requires a User Steam ID, and an API Key to the Steam Web API, use the link above for steps.
Store these in a `.env` file in the projects root directory.
```
STEAM_API_KEY=your_secret_api_key_here
STEAM_USER_ID=your_steam_id_here
```

Default configuration shows the top three games sorted by highest playtime over the last two weeks.
I most use it to look at games I've been playing recently when my PC boots up.

# Todo
- Some kinda setup process for `.env` for users to configure.
- Add arguments to the LoadUser main, allowing for configuration of amount of games shown, time period, etc.