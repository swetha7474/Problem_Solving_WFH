word = input("Enter word - ")
count = 0
for i in range (0,len(word)):
    if word[i] == 'A' or word[i] == 'e' or word[i] == 'E' or word[i] == 'e' or word[i] == 'I' or word[i] == 'i' or word[i] == 'O' or word[i] == 'o' or word[i] == 'U' or word[i] == 'u':
        count = count + 1

print(count)