while True:
    try:
        ryggsäck = ["ficklampa", "vattenflaska", "karta", "kompass"]
        val = int(input("Vilket föremål vill du ta fram (0-3)? "))
        print(f"Du tog fram: {ryggsäck[val]}")
        break
    except ValueError:
        print("Använd bara siffror tack")
    except IndexError:
        print("Skriv in en siffra mellan 0-3")
