while True:
    try:
        ålder = int(input("Hur gammal är du? "))
        break
    except ValueError:
        print("Använd endast siffror tack")
        continue
print(ålder)