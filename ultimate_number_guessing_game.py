import random

print("🎮 Welcome to the Ultimate Number Guessing Game 🎮")

name = input("Enter your name: ")
print("Hello", name, "! Let's start the game 😎")

print("\nSelect Difficulty Level:")
print("1. Easy (1 to 50, 10 chances)")
print("2. Hard (1 to 100, 7 chances)")

level = int(input("Enter 1 or 2: "))

if level == 1:
    number = random.randint(1, 50)
    chances = 10
    print("\nYou selected EASY mode!")
elif level == 2:
    number = random.randint(1, 100)
    chances = 7
    print("\nYou selected HARD mode!")
else:
    print("Invalid choice! Defaulting to EASY mode.")
    number = random.randint(1, 50)
    chances = 10

score = 100

while chances > 0:
    guess = int(input("\nEnter your guess: "))
    
    if guess == number:
        print("🎉 Congratulations!", name, "You guessed it right!")
        print("Your final score is:", score)
        break
    elif guess < number:
        print("Too Low 📉")
    else:
        print("Too High 📈")
    
    chances -= 1
    score -= 10
    print("Chances left:", chances)

if chances == 0:
    print("\n💀 Game Over!")
    print("The correct number was:", number)
