import requests
am = int(input("How many jokes do you want to see? "))
ty = int(input("Would you like to a single parter or a two parter (say 1 or 2) "))
if ty == 1:
    for a in range(0,am):
      joke = requests.get("https://v2.jokeapi.dev/joke/Any?blacklistFlags=nsfw,religious,political,racist,sexist,explicit&type=single").json()
      print("")
      print(joke["joke"])
      print("")
if ty == 2:
    for b in range(0,am):
      joke2Part = requests.get("https://v2.jokeapi.dev/joke/Any?blacklistFlags=nsfw,religious,political,racist,sexist,explicit&type=twopart").json()
      print("")
      print(joke2Part["setup"])
      print(joke2Part["delivery"])
      print("")