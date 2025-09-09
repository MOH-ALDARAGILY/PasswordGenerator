import random

LETTERS = [
    "a",
    "b",
    "c",
    "d",
    "e",
    "f",
    "g",
    "h",
    "i",
    "j",
    "k",
    "l",
    "m",
    "n",
    "o",
    "p",
    "q",
    "r",
    "s",
    "t",
    "u",
    "v",
    "w",
    "x",
    "y",
    "z",
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
    "G",
    "H",
    "I",
    "J",
    "K",
    "L",
    "M",
    "N",
    "O",
    "P",
    "Q",
    "R",
    "S",
    "T",
    "U",
    "V",
    "W",
    "X",
    "Y",
    "Z",
]
NUMBERS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
SYMBOLS = ["!", "#", "$", "%", "&", "(", ")", "*", "+"]


num_of_letters = int(input("How many letters would you like in the password? "))
num_of_symbols = int(input("How many symbols? "))
num_of_numbers = int(input("How many numbers? "))

password = ""

for _ in range(num_of_letters):
    password += random.choice(LETTERS)

for _ in range(num_of_symbols):
    password += random.choice(SYMBOLS)

for _ in range(num_of_numbers):
    password += random.choice(NUMBERS)

password = "".join(random.sample(password, len(password)))

print(f"Your password is: {password}")
