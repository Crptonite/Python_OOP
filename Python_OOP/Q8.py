# Membership operators
# https://www.youtube.com/watch?v=OJ5E7VLsZQM

word = "APPLE"

letter = input ("Guess a letter in the secret word: ").upper()\
if letter in word:
    print("Correct")
else:
    print("Wrong")

