a = 'Hi_Bro'
b = 'CUO'

print("a[3] =", a[3])                         # Output: B
print("a[3:] =", a[3:])                       # Output: Bro
print("a[:3] =", a[:3])                       # Output: Hi_
print("a[:-2] =", a[:-2])                     # Output: Hi_B
print("a[-3:] =", a[-3:])                     # Output: Bro

print("\nCharacters in 'a':")
for i in a:
    print("Character:", i)                   # Each character on a new line

print("Length of a =", len(a))               # Output: 6

print("'hi' in a? =>", "hi" in a)            # Output: False (case-sensitive)

print("a.upper() =", a.upper())              # Output: HI_BRO
print("a.lower() =", a.lower())              # Output: hi_bro

print("a + b =", a + b)                      # Output: Hi_BroCUO

print("a.count('B') =", a.count('B'))        # Output: 1
print("a.count('B', 2, 5) =", a.count('B', 2, 5))  # Output: 1

# Format example
text = "over all usage {price:.2f} Rs"
print("Formatted string (price=50) =", text.format(price=50))  # Output: over all usage 50.00 Rs

text = "over all usage {price:.2f} Rs" ,
print("Again formatted string (price=50) =", text.format(price=50))  # Output: over all usage 50.00 Rs

print("a.split('_') =", a.split('_'))        # Output: 999999999999999999999999999999999999999
print("a.replace('Bro', 'Sis') =", a.replace("Bro", "Sis"))  # Output: Hi_Sis

print("a.strip() =", a.strip())              # Output: Hi_Bro (no extra spaces to strip)
print("a.lstrip() =", a.lstrip())            # Output: Hi_Bro
print("a.rstrip() =", a.rstrip())            # Output: Hi_Bro

print("a.isalnum() =", a.isalnum())          # Output: False (contains _)
print("a.title() =", a.title())              # Output: Hi_Bro
