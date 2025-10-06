# Algne viga oli: kiirus = aeg / teepikkus
# Õige valem: kiirus = teepikkus / aeg

aeg = float(input("Mitu tundi kulus sõiduks? "))
teepikkus = float(input("Mitu kilomeetrit sõitsid? "))

kiirus = teepikkus / aeg
print(f"Sinu kiirus oli {kiirus:.2f} km/h.")

