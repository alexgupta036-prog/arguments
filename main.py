#Create a funtion to calculate the total bill you have to pay at a resturant take 2 arguments from 
#the user, 1 is the bill amount and 2nd is the tip percentage 

def calculate(bill,tip):
    tip_in_money = (tip/100)*bill
    total = tip_in_money + bill 
    print(total)
bill = int(input("Enter the total bill: "))
tip = int(input("Enter the tip precentage: "))
calculate(bill,tip)

    

    