import random
import time

print("🏃‍♂️ Welcome to DANGER DASH! 🏃‍♀️")
print("You are running in the jungle. Jump over obstacles to stay alive!")
print("Type 'jump' to jump, or anything else to keep running.\n")
time.sleep(1)

score = 0
playing = True

while playing:
    # Wait a bit between obstacles
    time.sleep(1)
    
    obstacle = random.choice(["rock", "fire", "none"])  # Random obstacle
    
    if obstacle == "none":
        print("✅ The path is clear! Keep running!")
        score += 1
        
    else:
        print(f"⚠️ A {obstacle} is ahead! What do you do?")
        action = input("Type 'jump' to jump: ").lower()
        
        if action == "jump":
            print("🦘 You jumped over it! Nice!")
            score += 2
        else:
            print(f"💥 Oh no! You hit the {obstacle}! Game Over!")
            playing = False

print(f"\nYour final score is: {score}")
print("Thanks for playing DANGER DASH!")
