# Imports
from pathlib import Path
import subprocess
import argparse

# Arguments for script
parser = argparse.ArgumentParser()
parser.add_argument("user",help = "If user is running this command")
args = parser.parse_args()

# Creating wallpaper_list
folder = Path.home() / "Pictures" / "wallpapers" / "papers"
papers = [p for p in folder.iterdir()]

# Taking input from user and actuall working
if args.user == "user":
    for i in range(len(papers)):
        print(str(i) + ") " + str(papers[i])[42::])
    wallpaper_number = int(input("\nPlease select a wallpaper by entering (0 - " + str(len(papers) - 1) + ") : "))
    wallpaper = str(papers[wallpaper_number])[42::]
    subprocess.run(["awww", "img", "/home/sillyfox/Pictures/wallpapers/papers/" + wallpaper])
    with open("/home/sillyfox/.config/wallpaper_changer/wallpaper_changer.conf", "w") as file:
        file.write(wallpaper)
else:
    try:
        with open("/home/sillyfox/.config/wallpaper_changer/wallpaper_changer.conf", "r") as file:
            wallpaper = file.read()
            subprocess.run(["awww", "img", "/home/sillyfox//Pictures/wallpapers/papers/" + wallpaper])
    except FileNotFoundError:
        print("Rerun with user flag for intilisation `python3 main.py user`\nWhile putting it in your hyprland.lua do `python3 /path/to/script/main.py hypr`")





