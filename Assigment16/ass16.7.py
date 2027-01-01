def Divisible(No):
    return No %5 ==0

def main():
    value = int(input("Enter a Number:"))

    print("Number is Divisible by 5 so:",Divisible(value))

if __name__=="__main__":
    main()    