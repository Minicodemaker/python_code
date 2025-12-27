n=input("enter the digits")
s=0
for i in n:
    s += int(i)

print(s)    


# second method

print(sum(int(i) for i in n))