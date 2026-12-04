vokaler = "aouåeiyäö"
undantag = "cx "

def översättning(text):
    resultat = ""
    for tecken in text:
        if tecken.lower() not in vokaler:
            if tecken.lower() in undantag:
                if tecken.lower() == "c":
                    while True:
                        val=input("Vill du att C ska vara som ett K eller som ett S? [k/s] ")
                        if val == "s":
                            resultat += "sos"
                            break
                        elif val == "k":
                            resultat += "kok"
                            break
                        else:
                            print("Välj ett av alternativen tack.")
                            continue
                   
                elif tecken.lower() == "x":
                    resultat += "koksos"
                elif tecken == " ":
                    resultat += " "
            else:
                resultat += tecken + "o" + tecken.lower() #så att det kan t.ex. bli Kok, inte KoK
        else:
            resultat += tecken

    return resultat

text = input("Skriv din mening här: ")
print(översättning(text))