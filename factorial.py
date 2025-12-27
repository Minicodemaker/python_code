# fact5 =5*4*3*2*1
# n! = n* (n-1)!   
#  by recursion method

def fact(n):
    if n==1 or n==0:
        return 1
    else:
        return n*fact(n-1)

a=fact(5)
print("factorial of 5",a)


# fact=1
# n=int(input("enter a number"))
# for i in range(1,n+1):
#     fact= fact*i

# print ("fact of n" , fact)
