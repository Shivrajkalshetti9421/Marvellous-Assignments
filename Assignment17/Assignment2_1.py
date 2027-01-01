from Arithmetic_module import *

def main():
    value1 = int(input("Enter first Number:"))
    value2 = int(input("Enter second Number:"))

    Ans = Add(value1,value2)
    print("Addition is:",Ans)

    
    Ans = Sub(value1,value2)
    print("Substraction is:",Ans)

    
    Ans = Mul(value1,value2)
    print("Multiplication is:",Ans)

    
    Ans = Div(value1,value2)
    print("Division is:",Ans)

if __name__=="__main__":
    main()
