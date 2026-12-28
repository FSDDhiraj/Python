#object contains data & code
#classes : a class is like a blueprint for creating objects
#attributes : variables defined inside the class are attributes
#methods : function inside class

class Animal:
    species = "Dog"
    def sound(self):
        print("bhaw!")
print(Animal().species)#access attribute
Animal().sound() # Call method
#a class is initialised only one time when we first run the program. and for accessing th attributes and methods awe have to first access the claass and then attributes and methods.

#easy to create a class ; 1. call the class inside a variable and that variable and that variable becomes an object.
#the object has all the powers of a class therefore a class object can access attributes and methods of a class.
class fruit:
    name = "Apple"
#creating an object
f = fruit()
#accessing the attribute
print(f.name)
# ------------------------------------------------------------
#constructor : a method which runs automatically when we call a class and this contructor function will target the objects location
class student:
    def __init__(self,name): #To target the objects location we use self keyword
        self.name = name # instance attribute
#creating an object with a value
s = student("riya")
#accessing the attribute
print(s.name)
#attributes and methods
#types of attribute : class : variable under class, Instance attribute - a attribute created using an instance like self.name is instance attribute

class car :
    wheels = 4 # class attribute
    def __init__(self,color):
        self.color = color # instance attribute

#types of methods, instance : this methods works with instance of class. this method can access and modify instance attributes
class Myclass:
    def instance_method(self):
        print("Its a instance method")

class factory:
    def __init__(self,material,zips,pockets):
        self.material = material
        self.zips = zips
        self.pockets = pockets
reebok = factory("leather",3,5)
campus = factory("nylon",3,4)
#self : used for location transfer
#and other are like material,zips,pockets are parameters
