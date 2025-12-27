#  largest number in a list

lst2=[1,5,4,8,23,44,1,5,32,11,32]
print(max(lst2))
print(min(lst2))
print(sum(lst2))

# remove dupicates in a list 
print(set(lst2))  

lst2.sort()
print(lst2)


# append
lst=[6,7,6,55,8,4,32,10]

lst.append(34)
print(lst)


lst.remove(55)
print(lst)

lst.reverse()
print("reverse",lst)

lst.append("harry")
print(lst)

lst.pop(6)
print(lst)

l1=[1,3,2,5,3]
l2=[2,5,6,4,43,6]

print(l2[0:2])
print(l2[0])


# merge two lists
merged=l1+l2
print("merged", merged)

# merge and remove common elements

print("list3",list(set(l1)&set(l2)))

# second largest no. in a list

l3=[4,6,56,2,31]
l3.sort()
print("second largest",l3[-2])


# descending order
l3.sort(reverse=True)
print(l3)


# zipping two lists
li=[2,5,4,4,6,7]
l=[2,7,8,9,'harry','manjot']
print(list(zip(li, l)))

# check if the list is empty

li2=[]
if not li2:
    print("empty")

    # convert string to list

s="harry"
list7=[]
for i in s:
    list7.append(i)
print(list7)    

print(list(s))
#

# convert a list to string

li4=['a','b','c']
print(''.join(li4))

# shuffle a list

import random
li5=[3,5,6,7]
random.shuffle(li5)
print(li5)

# list comprehension

listC=[1,2,3,4,5,6]
print(list(i**2 for i in listC))

print(list(i for i in listC if i%2==0))


Nested=[[1,2],[3,4]]
flat=[i for sub in Nested for i in sub]
print(flat)