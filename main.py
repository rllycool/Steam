import requests
import os
from dotenv import load_dotenv

def get_player_summary(api_key, steam_ids):
    base_url = "https://api.steampowered.com/ISteamUser/GetPlayerSummaries/v0002/"
    params = {
        "key": api_key,
        "steamids": steam_ids
    }
    try:
        # Raise an HTTPError for bad responses
        response = requests.get(base_url, params=params)
        response.raise_for_status()  
        data = response.json() 

        print(f"{RED}Steam Overview{NC}")
        # Parse json file
        if data and "response" in data and "players" in data["response"]:
            user_info = data["response"]["players"]
            if user_info:
                player_summary = user_info[0]
                print(f"Display Name: {player_summary.get('personaname')}")
                # print(f"\tProfile URL: {player_summary.get('profileurl')}")
                # print(f"\tLast Logoff: {player_summary.get('lastlogoff')}")
            else:
                print("No player found with that SteamID.")
        else:
            print("Unexpected API response format.")
        print()
            
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err} - Check your API key and SteamID64, and profile privacy.")
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Connection error occurred: {conn_err} - Check your internet connection.")
    except requests.exceptions.Timeout as timeout_err:
        print(f"Timeout error occurred: {timeout_err} - The request took too long.")
    except requests.exceptions.RequestException as req_err:
        print(f"An unexpected error occurred: {req_err}")

def get_recent_games(api_key, steam_ids) :
    base_url = "https://api.steampowered.com/IPlayerService/GetRecentlyPlayedGames/v0001/"
    params = {
        "key": api_key,
        "steamid": steam_ids,
        "format" : "xml=1",
        "count"  : 3
    }
    try:
        # Raise an HTTPError for bad responses
        response = requests.get(base_url, params=params)
        response.raise_for_status() 
        data = response.json() 

        if data and "response" in data:
            game_list = data["response"]["games"]
            # print(game_list)
            
            print(f"{RED}Recently Played:{NC}")
            for game in game_list:
                game_name = game["name"]

                format_time = "{:.1f}".format(game["playtime_2weeks"]/60)
                print(f"{game_name} {format_time} hrs")
        else:
            print("Unexpected API response format.")
        print()

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err} - Check your API key and SteamID64, and profile privacy.")
    except requests.exceptions.ConnectionError as conn_err:
        print(f"Connection error occurred: {conn_err} - Check your internet connection.")
    except requests.exceptions.Timeout as timeout_err:
        print(f"Timeout error occurred: {timeout_err} - The request took too long.")
    except requests.exceptions.RequestException as req_err:
        print(f"An unexpected error occurred: {req_err}")

# MAIN
load_dotenv()
STEAM_API_KEY = os.getenv('STEAM_API_KEY')
STEAM_USER_ID = os.getenv('STEAM_USER_ID')

# Colors
NC = "\033[0m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"

get_player_summary(STEAM_API_KEY, STEAM_USER_ID)
get_recent_games(STEAM_API_KEY, STEAM_USER_ID)