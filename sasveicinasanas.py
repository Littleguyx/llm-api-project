
from datetime import datetime

def get_day_greeting():
    hour = datetime.now().hour
    if hour < 6:
        return "Labrīt agri"
    elif hour < 12:
        return "Labrīt"
    elif hour < 18:
        return "Labdien"
    else:
        return "Labvakar"

def greetings(name):
    day_greeting = get_day_greeting()
    print(f"{day_greeting}, {name}!")

names = ["Anna", "Oskars", "Jenifere", "Valdis", "Chris", "Sasha"]

for name in names:
    greetings(name)