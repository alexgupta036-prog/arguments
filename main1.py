#create a function cube which takes a number as an argument and return the cube of the number
#create a seccond function check which takes a number as an argument. if a number is divisible by
#3 then it calls the first function else it will print it is not divisible by 3 

def cube(number):
    total = number * number * number
    return total

def divide(number2):
    if number2 % 3 == 0:
        result = cube(number2) 
        print(f"The cube is {result}")
    else:
        print("It is not divisible by 3")
number2 = int(input("Enter a number at once: "))
divide(number2)

    
    
