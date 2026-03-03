score_input = input("Unesite ocjenu (između 0.0 i 1.0): ")

try:
    
    score = float(score_input)
    if score < 0.0 or score > 1.0:
        print("Greška: Ocjena mora biti u rasponu od 0.0 do 1.0.")
    elif score >= 0.9:
        print("A")
    elif score >= 0.8:
        print("B")
    elif score >= 0.7:
        print("C")
    elif score >= 0.6:
        print("D")
    else:
        print("F")

except ValueError:
    
    print("Greška: Niste unijeli brojčanu vrijednost.")
