class Myclass:
    __privateVar=27;
    def __privMeth(self):
        print("I am an inside class variable")
    def hello(self):
        print("Private Variable value:-",Myclass.privatevar)
zoo=Myclass()
zoo.hello()
zoo.__privMeth