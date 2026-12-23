import os
import subprocess
import shutil
import sys
import json
import text as txt


def fill_in(command):
    final_command = []
    for part in command:
        if part.startswith("{") and part.endswith("}"):
            part = input(f"{part[1:-1]}: ").strip().strip("'\"")
            part = os.path.expanduser(part)
        if part:
            final_command.append(part)
    return final_command

def load_commands(path):
    try:
        with open(path) as file:
            return json.load(file)["commands"]
    except FileNotFoundError:
        txt.error(f"No such preset: {path}")
        sys.exit(1)
    except json.JSONDecodeError as error:
        txt.error(f"Bad JSON in {path}: {error}")
        sys.exit(1)

if len(sys.argv) != 2:
    txt.note("Usage: python {sys.argv[0]} <preset.json>")
    sys.exit(1)

if shutil.which("adb") is None:
    txt.error("adb not found. Install adb or add existing installation to PATH.")
    sys.exit(1)

commands = load_commands(sys.argv[1])

for command in commands: 
    result = subprocess.run(fill_in(command))
    if result.returncode != 0:
        print(f"Exit code: {result.returncode}")
        sys.exit(result.returncode)