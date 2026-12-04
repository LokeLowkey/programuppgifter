def registrera_användare(användarnamn, ålder):
    if användarnamn.strip() == "":
        raise ValueError("Användarnamnet får inte vara tomt")
    if not isinstance(ålder, int):
        raise TypeError("Åldern måste vara ett heltal")
    if ålder < 13:
        raise ValueError("Du är för ung din lilla unge")
    return "Användare registrerad!"
    
användarnamn = input("Skriv in ditt användarnamn: ")
ålder_input = input("Skriv in din ålder: ")

if ålder_input.isdigit():
    ålder = int(ålder_input)
else:
    ålder = ålder_input

print(registrera_användare(användarnamn, ålder))