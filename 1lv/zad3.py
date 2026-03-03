brojevi = []

while True:
    unos = input("Unesite broj (ili 'Done' za kraj): ")
    
    if unos == "Done":
        break
    
    try:
        broj = float(unos)
        brojevi.append(broj)
    except ValueError:
        print("Pogreška: Molimo unesite ispravan broj ili 'Done'.")

if brojevi:
    
    brojevi.sort()
    broj_elemenata = len(brojevi)
    srednja_vrijednost = sum(brojevi) / broj_elemenata
    minimalna = min(brojevi)
    maksimalna = max(brojevi)

    
    print(f"\nKoličina unesenih brojeva: {broj_elemenata}")
    print(f"Srednja vrijednost: {srednja_vrijednost}")
    print(f"Minimalna vrijednost: {minimalna}")
    print(f"Maksimalna vrijednost: {maksimalna}")
    print(f"Sortirana lista: {brojevi}")
else:
    print("Niste unijeli niti jedan broj.")
