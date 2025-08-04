# movie ticket booking

age = 65
student = 'yes'

ticket_price = 150.0


if age >=60 or student == 'yes':
    discount = ticket_price * 0.12
    ticket_price -= discount
    print("discount is applicable")
else:
    print("discount is not applicable")
print ('ticket price', ticket_price)

"""------------------"""
print("-------------------")

print("12 percent discount")if age >=60 or student == 'yes' else print("no discount")


