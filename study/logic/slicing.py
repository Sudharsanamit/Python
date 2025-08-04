def slicing(string,start,end):
    result=""
    for i in range (len(string)):
        if start<=i<end:
            result+=string[i]
    return result

strr="sudharsanam"
print(slicing(strr,3,8))
