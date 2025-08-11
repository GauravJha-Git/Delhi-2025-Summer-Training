#Reversing words in a line if its even and keeping it at the place as it is and not reversing it when odd
line = input("Enter a line: ")
words = line.split()
reversed_words = []
for word in words:
    if len(word) % 2 == 0:
        reversed_words.append(word[::-1])
    else:
        reversed_words.append(word)
reversed_line = ' '.join(reversed_words)
print(reversed_line)