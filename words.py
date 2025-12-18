text= input("Enter some text: ")
n=int(input("Enter a number n: "))

list_of_words= text.split()

word_dict= dict()   

for word in list_of_words:
    if word in word_dict:
        word_dict[word] += 1
    else:
        word_dict[word] = 1
most_frequent_words= sorted(word_dict.items(), key=lambda item: item[1], reverse=True)[:n]
for word, frequency in most_frequent_words:
    print(f"{word}: {frequency}")   
    
