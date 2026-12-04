def celsius_till_kelvin(celsius):
    if celsius < -273.15:
        raise ValueError("Temperaturen kan inte vara under den absoluta nollpunkten.")
    return celsius + 273.15

celsius = float(input("Hur mycket celsius vill du omvandla till kelvin? "))

print(celsius_till_kelvin(celsius))