def total_euro(sati, satnica):
    return sati * satnica

try:

 radni_sati = float(input("Unesite radne sate: "))
 iznos_po_satu = float(input("Unesite iznos po radnom satu: "))

 zarada = total_euro(radni_sati, iznos_po_satu)

 print(f"Ukupna zarada iznosi: {zarada} EUR")

except ValueError:
 print("Greška u unešenoj vrijednosti")
