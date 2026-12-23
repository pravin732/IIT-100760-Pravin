
sentence=input("Enter the Sentence : ")
count=len(sentence)

print("Number of characters: ",count)
countSplit=sentence.split()

print("Number of Word:",countSplit)

vowel="aeiouAEIOU"
num_vowel=0
for char in sentence:
 if char in vowel:
   num_vowel += 1

print("Number of vowels:",num_vowel)
