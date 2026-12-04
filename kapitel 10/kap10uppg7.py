def skapa_lösenord(lösenord):
    assert len(lösenord) >= 8 
    assert "12345678" not in lösenord

while True:
    try:
        lösenord = input("Vad är ditt lösenord? ")
        skapa_lösenord(lösenord)
        print("Lösenordet är godkänt!")
        break
    except AssertionError:
        print("Gör ett nytt lösenord noob")