Check = lambda Num :(Num % 5==0)

def main():
    No = int(input("Enter the Number:"))

    print("The Number is divisible by 5:",Check(No))

if __name__=="__main__":
    main()    