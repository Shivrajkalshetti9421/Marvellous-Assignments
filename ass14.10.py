Largest = lambda No1,No2,No3 : max(No1 ,No2 ,No3)

def main():
    value1= int(input("Enter first Number:"))
    value2= int(input("Enter second Number:"))
    value3= int(input("Enter third Number:"))

    print("Largest Number is :",Largest(value1,value2,value3))

if __name__=="__main__":
    main() 