li=['banana','cherries','apple','almond']
print(li.count('cherries'))
print(li.index('cherries'))
print(li[::-1])

print(li.reverse())
print(li)

print(li.sort())
print(li)

print(li.sort(reverse=True))

li_with_a=[]
for all_item in li:
    if 'a' in all_item:
        li_with_a.append(all_item)
    print(li_with_a)



