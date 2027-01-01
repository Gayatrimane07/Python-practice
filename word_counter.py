text = input("Ek line likho: ")

words = text.split()
print("Total shabd:", len(words))
print("Total akshar:", len(text))

longest = max(words, key=len)
print("Sabse lamba shabd:", longest)