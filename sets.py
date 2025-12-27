s=set()
print(type(s))

set1={1,2,4,5,6,7,"henry"}
set2={1,2,'henry'}

print(set1.union(set2))
print(set1|set2)
print(set1.intersection(set2))
print(set1&set2)

      
a = [1,2,3]
b = [3,4,5]
print(list(set(a) & set(b)))

     