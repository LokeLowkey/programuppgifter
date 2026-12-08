def räkna(tal1, tal2, operator):
    if operator == "+":
        return tal1 + tal2
    elif operator == "-":
        return tal1 - tal2
    elif operator == "*":
        return tal1 * tal2
    elif operator == "/":
        if tal2 == 0:
            raise ZeroDivisionError("Det går inte att dela med noll noob")
        return tal1 / tal2
    else:
        raise ValueError("Ogiltigt räknesätt.")
    
while True:
    svar = input("Skriv ett tal, eller 'avsluta' för att avsluta: ")
    if svar == 'avsluta':
        break

    try:
        tal1 = float(svar)
        operator = input("Välj räknesätt: (+, -, *, /) ")
        tal2 = float(input("Skriv ett tal till: "))

        resultat = räkna(tal1, tal2, operator)
        print("Svar: ", resultat)
    except ValueError:
        print("Du har skrivit fel, försök igen.")