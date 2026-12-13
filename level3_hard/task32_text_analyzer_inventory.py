"""Analyze paragraph text and maintain a small inventory dictionary."""
import string

# Remove punctuation before splitting so words count cleanly.
paragraph = input("Enter paragraph: ")
clean = paragraph.lower().translate(str.maketrans('', '', string.punctuation))
words = clean.split()
frequencies = {}
for word in words:
    frequencies[word] = frequencies.get(word, 0) + 1
print("Word frequencies:", frequencies)
print("Top 3:", sorted(frequencies.items(), key=lambda item: (-item[1], item[0]))[:3])
print("Unique words:", len(set(words)))
print("Longest word:", max(words, key=len) if words else "")

inventory = {
    'pen': {'price':10,'qty':50},
    'notebook': {'price':60,'qty':15},
    'bag': {'price':750,'qty':8},
    'bottle': {'price':120,'qty':30}
}
item_values = [details['price'] * details['qty'] for details in inventory.values()]
total_value = sum(item_values)
print(f"Stock value: {' + '.join(str(value) for value in item_values)} = {total_value}")
low_stock = [name for name, details in inventory.items() if details['qty'] < 20]
print("Low stock:", ", ".join(low_stock))
for details in inventory.values():
    if details['price'] > 100:
        details['price'] *= 0.90
inventory['eraser'] = {'price': 5, 'qty': 100}
del inventory['pen']
print("Final inventory:")
for name, details in inventory.items():
    print(name, details)
