# TODO: Import datetime, Path, and random

from datetime import datetime
from pathlib import Path
import random


# TODO: Build the path to data/attendees.txt next to this file with Path(__file__).parent
from pathlib import Path

folder = Path(__file__).parent
names_file = folder / "data" / "attendees.txt"

print(names_file.name)
print(names_file.exists())

names = names_file.read_text().splitlines()
print(names)

# TODO: Read the names, one per line
names = ["Roms", "Herns", "Reg", "Chiqui"]

# TODO: Pick one random winner

random_winner = random.choice(names)

# TODO: Print "2026-12-16 10:42 Winner: Carla Diaz" with the current date and time

print(f"{datetime.now()} Winner is: {random_winner}")