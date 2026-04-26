import os
from games.rock_paper import play_rps
from games.dice_roll import play_dice

def clear_screen():
    # Clears terminal for a clean professional look
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    while True:
        print("\n" + "═"*30)
        print("      🕹️  GAME CENTRAL  🕹️")
        print("═"*30)
        print(" [1] Stone, Paper, Scissors")
        print(" [2] Lucky Dice Roll")
        print(" [3] Exit System")
        print("═"*30)
        
        choice = input("\nSECURE_USER@GAMECENTRAL:~$ ")

        if choice == '1':
            play_rps()
        elif choice == '2':
            play_dice()
        elif choice == '3':
            print("\nShutting down... Goodbye Player!")
            break
        else:
            print("\n⚠️  Command not recognized.")
        
        input("\nPress Enter to return to menu...")
        clear_screen()

if __name__ == "__main__":
    clear_screen()
    main()