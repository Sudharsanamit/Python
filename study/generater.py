def gen_hello():
    yield "1-hi_bro"
    print("2-hi")
    yield "3-hi_bro"
# no wrong
print(next(gen_hello()))
print(next(gen_hello()))
print(next(gen_hello()))

print("-----------------------------")
# corrct
gen_object = gen_hello()
print(next(gen_object))
print(next(gen_object))
# print(next(gen_object))

print("-----------without yield")

get_item = (num for num in range (1,10))
print(list(get_item))

