import sys
from colorama import Fore

def error(message):
    print(Fore.RED + f"[-] {message}")
    sys.exit(1)

def success(message):
    print(Fore.GREEN + f"[+] {message}")

def note(message):
    print(Fore.BLUE + f"[/] {message}")