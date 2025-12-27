from collections import defaultdict

d= defaultdict(int)
print(d)
d['a'] += 1
print(d)
print(d['a'])

d2= defaultdict(str)
print(d2)
d2['a'] = 'gagan'
print(d2)

d3=defaultdict(list)
d3['fruit'].append('apple')

d3['fruit'].append('kiwi')
print(d3)


#  it can be used as a counter, automatically creates a default value for missing keys avoiding errors

s="harry"
d4=defaultdict(int)
for i in s:
    d4['a'] +=1

print(d4)
