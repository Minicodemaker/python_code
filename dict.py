
# merge 2 dictionaries
dict1={'name':'gagan','age':24}
dict2={'school':'dav','city':'rajpura'}
dict1.update(dict2)
print(dict1)

d1={"name":'gagan',"age":24}
print(d1.items())
print(d1.keys())
print(d1.values())
print(d1['name'])
# d1.update({"friend":'harry'})
# print(d1)
# d1.update({"name":"henry"})
# print(d1)

d1['name']='perry'
print(d1)

for k,v in dict1.items():
    if v==24:
        print(k)

# dictionary comprehension

print({x:x*x for x in range(5)})


d1={"roll": 2 ,"age":24}
print({k:x*x for k,x in d1.items()})

# check max in dict by value
print(max(d1.values()))

# sort dictionary by value
dict4={'a':2,'b':5,'c':1}
print(sorted(dict4.items(), key=lambda x:x[1]))
print(sorted(dict4.items(), key=lambda x:x[1] ,reverse=True))


