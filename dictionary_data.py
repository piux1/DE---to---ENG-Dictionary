#Creating our Dictionary Data:
de_to_en = {
    # Greetings & Basics (1-10)
    "hallo": "hello",
    "tschuess": "goodbye",
    "danke": "thank you",
    "bitte": "please",
    "ja": "yes",
    "nein": "no",
    "entschuldigung": "excuse me",
    "willkommen": "welcome",
    "guten morgen": "good morning",
    "guten tag": "good day",

    # People & Family (11-25)
    "mutter": "mother",
    "vater": "father",
    "kind": "child",
    "familie": "family",
    "freund": "friend",
    "mann": "man",
    "frau": "woman",
    "junge": "boy",
    "maedchen": "girl",
    "bruder": "brother",
    "schwester": "sister",
    "sohn": "son",
    "tochter": "daughter",
    "baby": "baby",
    "arzt": "doctor",

    # Animals (26-40)
    "katze": "cat",
    "hund": "dog",
    "maus": "mouse",
    "pferd": "horse",
    "vogel": "bird",
    "fisch": "fish",
    "baer": "bear",
    "kuh": "cow",
    "schaf": "sheep",
    "schwein": "pig",
    "loewe": "lion",
    "elefant": "elefant",
    "spinne": "spider",
    "schlange": "snake",
    "schildkroete": "turtle",

    # Food & Drink (41-55)
    "wasser": "water",
    "brot": "bread",
    "kaffee": "coffee",
    "tee": "tea",
    "milch": "milk",
    "apfel": "apple",
    "banane": "banana",
    "fleisch": "meat",
    "kaese": "cheese",
    "ei": "egg",
    "gemuese": "vegetables",
    "obst": "fruit",
    "suppe": "soup",
    "reis": "rice",
    "salz": "salt",

    # Time & Days (56-70)
    "jahr": "year",
    "monat": "month",
    "woche": "week",
    "tag": "day",
    "stunde": "hour",
    "minute": "minute",
    "sekunde": "second",
    "heute": "today",
    "morgen": "tomorrow",
    "gestern": "yesterday",
    "zeit": "time",
    "uhr": "clock",
    "nacht": "night",
    "abend": "evening",
    "mittag": "noon",

    # Places & Objects (71-85)
    "haus": "house",
    "auto": "car",
    "schule": "school",
    "buch": "book",
    "stadt": "city",
    "land": "country",
    "tisch": "table",
    "stuhl": "chair",
    "bett": "bed",
    "fenster": "window",
    "tuer": "door",
    "strasse": "street",
    "geld": "money",
    "papier": "paper",
    "telefon": "telephone",

    # Descriptions / Adjectives (86-100)
    "gut": "good",
    "schlecht": "bad",
    "gross": "big",
    "klein": "small",
    "schoen": "beautiful",
    "haesslich": "ugly",
    "neu": "new",
    "alt": "old",
    "schnell": "fast",
    "langsam": "slow",
    "heiss": "hot",
    "kalt": "cold",
    "muede": "tired",
    "gluecklich": "happy",
    "traurig": "sad"
}
# Asking the user for a word
while True:
    user_word = input("Enter a German word: ").lower()

#Check if the user wants to quit
    if user_word == "exit":
        print("Tschuess! Thanks for using the dictionary.")
        break  # This stops the loop

#Checking the printing translation:
    if user_word in de_to_en:
        print("The English meaning of this: " + de_to_en[user_word])
    else:
        print("Sorry, we don't have the word in our Dictionary yet!")
          