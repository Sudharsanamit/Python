# try:
#     print("No error here")
# except:
#     print("Error occurred")
# else:
#     print("Code ran successfully")  # Runs only if no error
# finally:
#     print("This will always run")   # Always runs


try:
    a=10
    b=a/0
    print(b)
except ZeroDivisionError:
    print("cant divisible by 0")
finally:
    print("exception handling")

print("---------------")

#  Raising Exceptions Manually
# You can raise your own exceptions using raise:
try:
    age = -5
    if age < 0:
        raise ValueError("Age cannot be negative")
except ValueError as ve:
    print("Error:", ve)
    