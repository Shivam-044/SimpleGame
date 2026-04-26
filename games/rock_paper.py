import random
import time

def play_rps():
    options = ["stone", "paper", "scissors"]
    print("\n--- 🗿 Stone 📄 Paper ✂️ Scissors ---")
    user_choice = input("Your move: ").lower()
    
    if user_choice not in options:
        print("❌ Invalid choice! Try stone, paper, or scissors.")
        return

    print("🤖 Computer is thinking...")
    time.sleep(1)
    
    comp_choice = random.choice(options)
    print(f"Result: You [{user_choice.upper()}] vs Computer [{comp_choice.upper()}]")

    if user_choice == comp_choice:
        print("🤝 IT'S A TIE!")
    elif (user_choice == "stone" and comp_choice == "scissors") or \
         (user_choice == "paper" and comp_choice == "stone") or \
         (user_choice == "scissors" and comp_choice == "paper"):
        print("✨ WINNER: YOU!")
    else:
        print("💀 WINNER: COMPUTER")