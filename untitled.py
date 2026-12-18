# Remove duplicate occurence of letter from a string
S = "abcabdceefgfdh"
S = sorted(set(S))
#print(S)

S = "abcbdcefgcfdeh"
S = S.split()
print(S)
D = {}
for letter in S:
  D[letter] = D.get(letter,0) + 1

print(D)
print(list(D.keys()))
