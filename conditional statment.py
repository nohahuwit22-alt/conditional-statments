#conditional statemnt



num = 3
if num > 0:
    print(num, "is a positive number")

num = -1
if num > 0:
    print(num, "is a positive number")

#profit or loss
actual_cost = float(input("please enter the actual product price: "))
sale_amount = float(input("please enter the sales amount: "))
                          
if (sale_amount > actual_cost):
    amount = sale_amount - actual_cost
    print("total profit = {0}".format(amount))
else:
    print("NO PROFIT!!!")

    #checking if the number is greater or smaller
    i = int(input("enter a number : "))
    if(i < 15):
        print ("i is smaller than 15")
        print("i'm in if block")
    else:
        print("i is greater than 15")
        print("i'm in else block")

#odd even
number = int(input("enter number to check"))
print("number to be checked :", number)

if number%2==0 :
    print("this is an even number")

else:
    print("this is an odd number")

