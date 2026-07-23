class A:
    def __init__(self ):
        print("new obj created from A")

    def show(self):
        print("from A")

class B(A):
    def __init__(self):
       print("new obj created from B")
    def show(self):
       print("from B")
obj=A()
obj.show()
objb=B()
objb.show()