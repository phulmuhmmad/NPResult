import os
import neb_result
import see_result
from colorama import init, Fore, Back, Style

init(autoreset=True)
def banner():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Fore.CYAN + Style.BRIGHT + """
    ███╗   ██╗██████╗ ██████╗ ███████╗███████╗██╗   ██╗██╗  ████████╗███████╗
    ████╗  ██║██╔══██╗██╔══██╗██╔════╝██╔════╝██║   ██║██║  ╚══██╔══╝██╔════╝
    ██╔██╗ ██║██████╔╝██████╔╝█████╗  ███████╗██║   ██║██║     ██║   ███████╗
    ██║╚██╗██║██╔═══╝ ██╔══██╗██╔══╝  ╚════██║██║   ██║██║     ██║   ╚════██║
    ██║ ╚████║██║     ██║  ██║███████╗███████║╚██████╔╝███████╗██║   ███████║
    ╚═╝  ╚═══╝╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝ ╚═════╝ ╚══════╝╚═╝   ╚══════╝
    """ + Style.RESET_ALL)
    print(Fore.GREEN + "Welcome to the Result Display Program!" + Style.RESET_ALL)
    print(Fore.YELLOW + "This program helps you view NEB and SEE results." + Style.RESET_ALL)
    print(Fore.BLUE + "Developed by: Dilshaad Sheikh (phul mohmad)" + Style.RESET_ALL)
    print(Fore.BLUE + "Facebook: https://www.facebook.com/dilshaad.shaikh.175812" + Style.RESET_ALL)
    print(Fore.BLUE + "Website: https://phulmohmad.com.np" + Style.RESET_ALL)
    print(Fore.BLUE + "GitHub: https://github.com/phulmuhmmad" + Style.RESET_ALL)
    print()
def main():
    banner()
    while True:
        print(Fore.BLUE + "Please select the type of result you want to see:" + Style.RESET_ALL)
        print(Fore.MAGENTA + "1. NEB Result" + Style.RESET_ALL)
        print(Fore.MAGENTA + "2. SEE Result" + Style.RESET_ALL)
        print(Fore.RED + "3. Exit" + Style.RESET_ALL)
        choice = input(Fore.CYAN + "Enter your choice (1/2/3): " + Style.RESET_ALL)
        if choice == '1':
            neb_result.display_neb_result()
        elif choice == '2':
            input(Fore.YELLOW + "Make sure you have the symbole.csv file in the same directory with the correct format." + Style.RESET_ALL) 
            see_result.display_see_result()
        elif choice == '3':
            print(Fore.GREEN + "Exiting the program. Goodbye!" + Style.RESET_ALL)
            break
        else:
            print(Fore.RED + "Invalid choice. Please try again." + Style.RESET_ALL)
        input(Fore.YELLOW + "Press Enter to continue..." + Style.RESET_ALL)
        banner()  # Redisplay banner after each action

if __name__ == "__main__":
    main()
