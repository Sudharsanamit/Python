import sys

if (sys.argv ==2):
    print("usage python email generater frequires full name and last name")
    sys.exit()

first_name = sys.argv[1]
last_name =sys.argv[2]

email = first_name.lower().replace(" ",'.') + last_name + "@gmail.com"

print("\n -----profile------")
print(first_name+' '+last_name)
print(email)

"""  input type in terminal"""

# (.venv) PS D:\python> python study\shedule.py sudharsanam v
#
#  -----profile------
# sudharsanam v
# sudharsanamv@gmail.com
# (.venv) PS D:\python>
