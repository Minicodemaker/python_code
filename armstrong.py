n=int(input("enter a number"))

string=str(n)

s=0

for i in string:
    s += int(i)**3

if s==n:
    print("armstrong no.")
else:
    print("not an armstrong no.")    



# second method

s= sum(int(i)**3 for i in string)
if s==n:
    print("armstrong ")
else:
    print("not armstrong")