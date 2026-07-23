class student:
    def __init__(current,name,rollno):
        current.name=name
        current.rollno=rollno


    def display(current):
        print(f"name :{current.name},rollno : {current.rollno}")

s1=student("luffy",000)
s2=student("zoro", 129)    
s3=student("joyboy",345)  

s1.display()
s2.display()
s3.display()