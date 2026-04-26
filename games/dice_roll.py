import random

def play_dice():
    print("Rolling the dice...")
    user_roll = random.randint(1, 6)
    comp_roll = random.randint(1, 6)
    
    print(f"You rolled: {user_roll}")
    print(f"Computer rolled: {comp_roll}")

    if user_roll > comp_roll:
        print("🏆 Higher roll! You Win!")
    elif comp_roll > user_roll:
        print("📉 Computer had the higher roll.")
    else:
        print("🤝 It's a Draw!")