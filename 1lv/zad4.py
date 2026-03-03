import string

file_path='song.txt'
word_freq = {}
    
try:
        with open(file_path) as file:
            for line in file:
                words = line.lower().split()
                
                for word in words:
                    if word in word_freq:
                        word_freq[word] += 1
                    else:
                        word_freq[word] = 1

        print("Rječnik učestalosti riječi:")
        print(word_freq)
        
        jedinstvene_rijeci = [word for word, count in word_freq.items() if count == 1]
        
        print(f"Broj riječi koje se pojavljuju samo jednom: {len(jedinstvene_rijeci)}")
        print("Riječi koje se pojavljuju samo jednom:")
        print(jedinstvene_rijeci)
        
except FileNotFoundError:
        print(f"Datoteka '{file_path}' nije pronađena.")


