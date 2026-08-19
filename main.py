#Python Advanced

#---- Lambda Functions: anonymous function ------
square_lambda= lambda x:x*x
print(square_lambda(4))
print(" ")

students=[("Ali",85), ("Sara",79), ("Rahaf",98)]
sorted_students= sorted(students,key=lambda student: student[1])
print(sorted_students)
print(" ")

#lamda and map(map:apply a function to every element
numbers=[1,2,3,4,5,6]
squared=list(map(lambda x: x**2,numbers))
print(squared)
print(" ")

#lambda and filter (filter: for filtering through elements where lambda returns true
evens= list(filter(lambda x: x%2==0,numbers))
print(evens)
print(" ")

#----- Context Manager -------

#there  is 3 levels of using context manager
#Level 1: using a prebuilt one
with open("data.txt", "a") as f:
    f.write("Hello World")


#Level 2: build a context manager by using class
class RahafContext:
    def __enter__(self):
        print("Entering")
        return self
    def __exit__(self, exc_type, exc_val, traceback):
        print("Exiting")

with RahafContext():
    print("inside file")
print(" ")


#Level 3: build context manager by using @contextmanager
from contextlib import contextmanager
@contextmanager
def my_context_manager():
    print("entering the file")
    yield
    print("exiting the file")
    print(" ")

with my_context_manager():
    print("inside file")

#----- Decorators -----
#it is used to modify a function by another function

def decorator(func):
    def wrapper(*args, **kwargs):
        print("before")
        result= func(*args, **kwargs)
        print("after")
        print(" ")
        return result

    return wrapper
@decorator
def greet(name):
    print("Hello " + name)

greet("Rahaf")
