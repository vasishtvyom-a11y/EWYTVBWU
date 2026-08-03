class A:
    __privatervar=27
    def __privatermethod(self):
        print("Inside class")
    def hello(self):
            print("private var:",self.__privatervar)
foo=A()
foo.hello()

