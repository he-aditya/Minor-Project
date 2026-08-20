word = str(input("Enter the word: "))
lower_word = " ".join(word.lower().split())

split_word=  lower_word.split()

total_word=len(split_word)
unique_word=set(split_word)
repeated_word=[words for words in unique_word if split_word.count(words)>1 ]

print(f"Message: {lower_word}")
print(f"Total Words: {total_word}")
print(f"Unique Words: {unique_word}")
print(f"Repeated Words: {repeated_word}")

check_word=str(input("\nEnter the specific word to check in message: "))
if (check_word in lower_word):
    print("Word is present in message")
else:
    print("Word is not present in message")