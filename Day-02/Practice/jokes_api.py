import requests
import os

pj_url = "https://official-joke-api.appspot.com/random_joke"
dad_joke_url = "https://icanhazdadjoke.com/"

def get_joke(url_type, mood):
     headers = {
          "Accept": "application/json"
     }
     joke = requests.get(url = url_type, headers = headers)
     if mood == "dad":
          final_joke = joke.json()

     if mood == "pj":
          final_joke = joke.json()['setup'] + " " + joke.json()['punchline']
     return final_joke

mood = input("Enter your mood: ")
if mood == "dad":
     url_type = dad_joke_url
elif mood == "pj":
     url_type = pj_url
else:
     print("Invalid mood")
     exit()

final_joke = get_joke(url_type, mood)
print(final_joke)