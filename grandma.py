import random

print("Скажи что-то бабке:")
count = 0 

while True:
    message = input("")

    if message == "ПОКА!":
        count = count + 1

        if count == 3:
            print("ДО СВИДАНИЯ, МИЛЫЙ!")
            break
        
        year = random.randint(1930, 1950)
        print("НЕТ, НИ РАЗУ С", year, "ГОДА!")

    else:
        count = 0

        if message.isupper():
            year = random.randint(1930, 1950)
            print("НЕТ, НИ РАЗУ С", year, "ГОДА!")
        else:
            print("АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК!")
