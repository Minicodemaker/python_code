class Student:
    def func(self,name,age):
         self.name =name
         self.age =age
    

    def get_age(self):
        return self.age
    
    def set_age(self,age):
        if age>0:
            self.age= age
        else:
            print("invalid age")

a=Student()  
a.func("harry",18)
print(a.name,a.age)

print(a.name,a.get_age())

a.set_age(13)
print(a.name,a.get_age())
