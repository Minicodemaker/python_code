# find all the pairs with given sum
l=[1,2,3,4,5,6,7,8]
sum=6
pairlist=[]
for i in l:
    for j in l:
        if i+j==sum:
            pair=(i,j)
            pairlist.append(pair)

print(pairlist)    

#  or 

arr = [1,2,3,4,5]
k = 6
pair1 = [(i,j) for i in arr for j in arr if i+j == k]
print(pair1)
