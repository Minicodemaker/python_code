# COUNT uppercase or lowercase?
s='hellOgAgAN0'
print("uppercase",[sum(1 for i in s if i.isupper())])
print("lowercase",sum(1 for i in s if i.islower()))

print("is digit",[i for i in s if i.isdigit()])



# find the longest word
l=['python', 'java','django',"flask"]
print(max(l,key=len))




# second way
l=['python', 'java','django',"flask"]
d1={}
for i in l:
    d1[i]=len(i)
print(d1)
print(max(d1.items()))    

# using a loop

l=['python', 'java','django',"flask"]
max=0
for i in l: 
    if len(i)>max:
        max=len(i)
        word=i

print(word,max)
