a= int(input("enter a number"))
b= int(input("enter a number"))
c=input("enter the operation")
if c=='+':
    print(a+b)
elif c=='-':
    print(a-b)
elif c=="*":
    print(a*b)    
elif c=='/':
    print(a/b)  


# second way 
  

def cal(a,b,op):
    dict={'+':a+b,'-':a-b,'*':a*b,'/':a/b}
    return dict[op]

print(cal(2,3,'+'))

