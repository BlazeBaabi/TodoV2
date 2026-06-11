import requests
import tkinter as tk
import json
import os

settings = {
    "BG": ""
}

with open("tasksCache.json", "r") as file:
    data = json.load(file)

print(data)

requests.post("https://blazeblade.pythonanywhere.com/savetasks/", json=data)

r = requests.get("https://blazeblade.pythonanywhere.com/loadtasks")
d = r.json()
print(d)