# operator overloading

print(12+16)
print("gagan"+"deep")


# method overriding

class A:
    def speak(self):
        print("this is parent class")

class B(A):
    def speak(self):
        print("child class B")


class C(A):
    def speak(self):
        print("child class C")      

b=B()
c=C()

b.speak()
c.speak()