"""Analyze a sentence and check whether a second word is a palindrome."""
# Count vowels from a lowercase copy so both letter cases are included.
sentence = input()
print(f"Length: {len(sentence)} | Words: {len(sentence.split())} | Vowels: {sum(1 for char in sentence.lower() if char in 'aeiou')}")
print(f"UPPER: {sentence.upper()}")
print(f"lower: {sentence.lower()}")
print(f"Title: {sentence.title()}")
print(f"Reversed: {sentence[::-1]}")
word = input()
print(f"Palindrome: {word.lower() == word.lower()[::-1]}")
