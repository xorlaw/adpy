from colorama import Fore

def error(message):
    print(Fore.RED + "[-]", message)

def success(message):
    print(Fore.GREEN + "[+]", message)

def note(message):
    print(Fore.BLUE + "[/]", message)