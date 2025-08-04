string ="hi_bro"
rev=""
for i in range (len(string)-1,-1,-1):
    rev +=string[i]
print(rev)

"""----------method 2-----------------"""
text = "madam"
if text == text[::-1]:
    print(text,": Yes, it's a palindrome.")
else:
    print("No, it's not a palindrome.")

