import os

file_name = 'SMSSpamCollection.txt'
total_words_ham = 0
count_ham = 0
total_words_spam = 0
count_spam = 0
spam_with_exclamation = 0

try:
    with open(file_name) as file:
        for line in file:
           
            parts = line.strip().split('\t')
            label = parts[0]
            message = parts[1]
            words = message.split()
            word_count = len(words)
            
            if label == 'ham':
                total_words_ham += word_count
                count_ham += 1
            elif label == 'spam':
                total_words_spam += word_count
                count_spam += 1
        
                if message.strip().endswith('!'):
                    spam_with_exclamation += 1

    
    avg_ham = total_words_ham / count_ham
    avg_spam = total_words_spam / count_spam

    print(f"a) Prosječan broj riječi u ham porukama: {avg_ham:.2f}")
    print(f"   Prosječan broj riječi u spam porukama: {avg_spam:.2f}")
    print(f"b) Broj spam poruka koje završavaju uskličnikom: {spam_with_exclamation}")

except FileNotFoundError:
    print(f"Datoteka {file_name} nije pronađena.")
