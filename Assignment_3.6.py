#FunctionOne displays student ID
def x1():
    print("My Student ID is ManOrt0727")
#FunctionTwo asks the user for two number,
#add them togerther and return the total
def x2():
    num1 = int(input("Please anter a number: "))
    num2 = int(input("Please anter a number: "))
    total = num1 + num2
    print(f'The sum of {num1} and {num2} is {total}')
    #Sends the sum to main
    return total
#FunctionThree checks if the number is greater or less than 5
def x3(n):
    if n > 5:
        print("The sum is greater than 5.")
    else:
        print("The sum is 5 or less.")
    #Made 0727 into a string to keep the zero in front 
    return "0727"
def main():
    #Calls for functionOne
    x1()
    #Calls functionTwo so the user ca inout there numbers
    #and store the sum as returnTotel
    returnTotal = x2()
    #Passed the returnTotal to functionThree and gets the return value 0727
    ID = x3(returnTotal)
    #Display the ID gotten from functionThree 
    print(f'fuctionThree returned the value of {ID}')
#Strat the program
main()
