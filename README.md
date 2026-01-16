## About
This python script pulls a Steam User's information using the Steam API.
Default configuration shows the top three games sorted by highest playtime over the last two weeks.

I mostly use it to look at games I've been playing recently when my PC boots up.

<img width="463" height="293" alt="Screenshot 2026-01-16 110406" src="https://github.com/user-attachments/assets/77bfa03d-d48b-49e7-a485-3bf4a2554215" /> ![baba-bababooey-ezgif com-gif-maker (1)](https://github.com/user-attachments/assets/5bd7fba5-41de-4c2a-8fde-86021eb4427c)


## Setup
Requires a User Steam ID, and an API Key to the Steam Web API, use the link above for steps.

Store these in a `.env` file in the project root directory.

#### `.env`
```
STEAM_API_KEY=your_secret_api_key_here
STEAM_USER_ID=your_steam_id_here
```
## Reference
Steam Web API Walkthrough: https://developer.valvesoftware.com/wiki/Steam_Web_API

## Todos
- Some kinda setup process for `.env` for users to configure.
- Add arguments to the LoadUser main, allowing for configuration of amount of games shown, time period, etc.
