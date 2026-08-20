msg = input("Enter your sentence/words :")
a = msg.lower() #convert into lowercase of all letter
print(a)

l = msg.split() # split the message into individual words
print(l)

count = len(l) # count total number number of words
print(count)

s = msg.count('a') # count repeated words
print(s)

print('a' in msg) # check specific words in the sentence or words
print('t' in msg)

