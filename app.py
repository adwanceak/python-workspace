import requests
import os
import json

username = "gvanrossum"

try:
    response = requests.get(f"https://api.github.com/users/{username}")
    response.raise_for_status()
    data = response.json()

   

    print(f"Name: {data['name']}")
    print(f"Public repos: {data['public_repos']}")
    print(f"Followers: {data['followers']}")


    with open("repo.json" , "w") as f:
        json.dump(data, f, indent=2)
except requests.exceptions.ConnectionError:
    print("No internet connection")
except requests.exceptions.HTTPError as e:
    print(f"API error: {e}")
except KeyError as e:
    print(f"Unexpected response format: {e}")
except Exception as e:
    print(f"Something went wrong: {e}")
