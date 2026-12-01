def dela_nota(totalt, antal_personer):
    return totalt / antal_personer

while True:
    try:
        totalt = float(input("Hur mycket kostar notan totalt? "))
        antal_personer = int(input("Hur många personer var ni? "))
        resultat = dela_nota(totalt, antal_personer)
        print(f"Varje person får betala {resultat:.2f} kr.")
        break
    except ValueError:
        print("Använd bara siffror tack")
        continue
    except ZeroDivisionError:
        print("Notan kan inte delas med 0 personer.")
        continue

