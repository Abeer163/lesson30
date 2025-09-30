"""Write a program to create a class with following variables and methods - 1. Private variable named privateVar that contains an integer value 2. Create a private function privMeth that prints a message 3. Create a function hello that prints the value of privateVar 4. Create an object for the class and call all the functions."""
class myclass:
    __privateVar = 12

    def __privMeth(self):
        print("i am in the class myclass")

    def hello(self):
        print("the private variable is ",self.__privateVar)
ob = myclass()
ob.hello()
ob.__privateVar
ob.__privMeth()

