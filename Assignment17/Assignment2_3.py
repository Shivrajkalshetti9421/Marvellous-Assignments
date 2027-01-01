def factorial(value):
    result = 1
    for i in range(1,value+1):
        result *= i
    return result
def main():
    value = int(input("Enter a Number:"))

    print("Factorial of a given Number is:",factorial(value))

if __name__=="__main__":
    main()        