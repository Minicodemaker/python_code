st="harry"

print(len(st))

print(st.capitalize())

print(st.count("r"))

print(st.find('a'))

print(st.startswith('h'))


print(st.endswith('a'))

print(st.replace('rr','pp'))

# remove whitespaces
s=' gagan '
print(s.strip())

# word count in a string
s2="hello world"
print(len(s2.split()))

# check substring
print("world" in s2)

# power of a number

print(pow(2,3))
print(2**3)



# convert a string to list

s="gagandeep"
print(list(s))

#convert a list to string
l1=['a','b','c','d']
l2=['1','2','3','4']
print(''.join(l1))
print(''.join(l2))

# covert an integer list to string
l3=[1,2,3,4]
l4=[]
for i in l3:
    l4.append(str(i))
print(l4)
print(''.join(l4))
# or
print(''.join(str(i) for i in l3))


# reverse words in a string

s="hello how are you"
print(' '.join(s.split())[::-1])
print(' '.join(s.split()[::-1]))
