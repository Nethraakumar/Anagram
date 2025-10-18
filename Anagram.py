from itertools import permutations

word = input("Enter a word: ")
print("\nAnagrams:")
print(*{''.join(p) for p in permutations(word)}, sep='\n')
