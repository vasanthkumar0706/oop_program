#Parentclass
class Animal:
    def eat(self):
        print("Animals can eat")

    def sleep(self)
        print("Animals can sleep")

# Child class
class cat(Animal):
    def sound(self):
        print("meow meow")

class dog(Animal):
    def sound(self):
        print("woof woof")

#behaviour 
c = cat()
d = dog()

print("Cat behaviour:")
c.eat()
c.sound()
c.sleep()

print("dog behaviour:")
d.sound()
d.eat()
d.sleep()
        