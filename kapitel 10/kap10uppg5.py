def summera_lista(blandad_lista):
    total = 0
    for sak in blandad_lista:
        try:
            total += float(sak)
        except ValueError:
            print("Det här är ju bara bullshit, hoppar över...")
        except TypeError:
            print("Varför finns det None med i listan?")
    return total


data = ["10", "25.5", "2.5", "hej", None, "5", "100", None]
print("Summan blev:", summera_lista(data))
