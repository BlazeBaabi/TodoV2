import requests
import tkinter as tk
import json
import os

APIURL = "https://blazeblade.pythonanywhere.com"

settings = {
    "BG": ""
}

APIArgs = {
    "load": "/loadtasks",
    "save": "/savetasks/"
}


def saveServer():
    try:
        with open("tasksCache.json", "r") as file:
            data = json.load(file)
            response = requests.post(APIURL + APIArgs["save"], json=data)
            serverMessage = response.json()
            print(serverMessage)
    except:
        print("Data not found, save failed")

def loadServer():
    try:
        response = requests.get(APIURL + APIArgs["load"])
        data = response.json()
        with open("tasksCache.json", "w") as file:
            json.dump(data, file, indent=4)
    except:
        print("Data not found, load failed")


root = tk.Tk()

loadButton = tk.Button(root, command=loadServer, text="Load tasks")
loadButton.pack()

saveButton = tk.Button(root, command=saveServer, text="Save tasks")
saveButton.pack()

root.mainloop()