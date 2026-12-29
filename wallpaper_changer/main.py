# Imports
from pathlib import Path
import subprocess
import argparse

# Arguments for script
parser = argparse.ArgumentParser()
parser.add_argument("user",help = "If user is running this command or note")
args = parser.parse_args()

#
# Note : Except for what I commented as hardcoded everything else should  work :D
#

# Creating wallpaper_list
folder = Path.home() / "Pictures" / "wallpapers" / "papers" # Hardcoded path
papers = [p for p in folder.iterdir()]

# Taking input from user and actuall working
if args.user == "user":
    for i in range(len(papers)):
        print(str(i) + ") " + str(papers[i])[42::]) # This slicing is hardcoded changes the number 42 for your path

    wallpaper_number = int(input("\nPlease select a wallpaper by entering (0 - " + str(len(papers) - 1) + ") : "))

    wallpaper = str(papers[wallpaper_number])[42::] # This slicing is hardcoded changes the number 42 for your path

    subprocess.run(["awww", "img", "/home/sillyfox/Pictures/wallpapers/papers/" + wallpaper]) # Hardcoded path
    try:
        with open("/home/sillyfox/.config/wallpaper_changer/wallpaper_changer.conf", "w") as file: # Hardcoded path
            file.write(wallpaper)
    except FileNotFoundError:
        pass

else:
    try:
        with open("/home/sillyfox/.config/wallpaper_changer/wallpaper_changer.conf", "r") as file: # Hardcoded path
            wallpaper = file.read()
            subprocess.run(["awww", "img", "/home/sillyfox/Pictures/wallpapers/papers/" + wallpaper]) # Hardcoded path
    except FileNotFoundError:
        subprocess.run(["kitty","--hold","echo", "'wallpaper_changer_error: Rerun with user flag for intilisation `python3 /path/to/script/main.py user`\nWhile putting it in your hyprland.lua do `python3 /path/to/script/main.py hypr`'"])





