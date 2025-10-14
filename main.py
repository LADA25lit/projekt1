"""
TEXTOVÝ ANALYZÁTOR
Vytvořil: Ladislav Velfel
v kurzu Python Akademie - ENGETO 2025
"""

import string

# ZADANÝ TEXT - Seznam textů
TEXTS = [
    """Situated about 10 miles west of Kemmerer,
Fossil Butte is a ruggedly impressive
topographic feature that rises sharply
some 1000 feet above Twin Creek Valley
to an elevation of more than 7500 feet
above sea level. The butte is located just
north of US 30 and the Union Pacific Railroad,
which traverse the valley.""",

    """At the base of Fossil Butte are the bright
red, purple, yellow and gray beds of the Wasatch
Formation. Eroded portions of these horizontal
beds slope gradually upward from the valley floor
and steepen abruptly. Overlying them and extending
to the top of the butte are the much steeper
buff-to-white beds of the Green River Formation,
which are about 300 feet thick.""",

    """The monument contains 8198 acres and protects
a portion of the largest deposit of freshwater fish
fossils in the world. The richest fossil fish deposits
are found in multiple limestone layers, which lie some
100 feet below the top of the butte. The fossils
represent several varieties of perch, as well as
other freshwater genera and herring similar to those
in modern oceans. Other fish such as paddlefish,
garpike and stingray are also present.""",
]

# Seznam zadaných uživatelů
users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

# Přihlášení a kontrola uživatelů
username = input("Input username: ")
password = input("Input password: ")

print("-" * 40)

if username in users and users[username] == password:
    print(f"Welcome to the app, {username}")
else:
    print("Unregistered user, terminating the program...")
    exit()

print(f"We have {len(TEXTS)} texts to be analyzed.")
print("-" * 40)

# Výběr textu k analýze
choice_input = input(f"Enter a number between 1 and {len(TEXTS)} to select: ")

if not choice_input.isdigit():
    print("Invalid input, terminating the program...")
    exit()

choice = int(choice_input)

if not (1 <= choice <= len(TEXTS)):
    print("Invalid input, terminating the program...")
    exit()

# Analýza textu
selected_text = TEXTS[choice - 1]
words = selected_text.split()
clean_words = [word.strip(string.punctuation) for word in words]

word_count = len(clean_words)
titlecase_words = [w for w in clean_words if w.istitle()]
uppercase_words = [w for w in clean_words if w.isupper() and w.isalpha()]
lowercase_words = [w for w in clean_words if w.islower()]
numeric_strings = [w for w in clean_words if w.isdigit()]
numeric_sum = sum(int(w) for w in numeric_strings)

# Výpis výsledků analýzy
print('.' * 40)
print(f"There are {word_count} words in the selected text.")
print(f"There are {len(titlecase_words)} titlecase words.")
print(f"There are {len(uppercase_words)} uppercase words.")
print(f"There are {len(lowercase_words)} lowercase words.")
print(f"There are {len(numeric_strings)} numeric strings.")
print(f"The sum of all the numbers is {numeric_sum}.")
print('.' * 40)

# Graf četnosti výskytu délky slov
lengths = {}
for word in clean_words:
    lengths[len(word)] = lengths.get(len(word), 0) + 1

print("LEN|  OCCURENCES  |NR.")
print('-' * 40)
for length in sorted(lengths):
    stars = '*' * lengths[length]
    print(f"{length:>3}|{stars:<15}|{lengths[length]}")


