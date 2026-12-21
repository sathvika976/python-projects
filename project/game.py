
import random

print("===== NUMBER GUESSING GAME =====")

number = random.randint(1, 100)
attempts = 0
score = 100

while True:
    guess = int(input("Guess a number between 1 and 100: "))
    attempts += 1

    if guess == number:
        print("Congratulations! You guessed correctly.")
        print("Total Attempts:", attempts)
        print("Your Score:", score)
        break

    elif guess < number:
        print("Too low! Try again.")

    else:
        print("Too high! Try again.")

    score -= 10

    if score < 0:
        score = 0

print("\n===== WORD COUNTER =====")

filename = input("Enter the text file name: ")

try:
    with open(filename, "r") as file:
        text = file.read()

    words = text.lower().split()

    print("Total Words:", len(words))

    frequency = {}

    for word in words:
        word = word.strip(".,!?;:\"'()")

        if word:
            frequency[word] = frequency.get(word, 0) + 1

    print("\nWord Frequency:")

    for word, count in frequency.items():
        print(word, ":", count)

except FileNotFoundError:
    print("File not found! Please check the file name.")
