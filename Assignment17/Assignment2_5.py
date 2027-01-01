def check (Num):
    if Num <=1:
        return False

    i = 2
    while i*i<=Num:
        if Num % i ==0:
            return False
        i += 1
    return True

def main():
    value = int(input("Enter a Number:"))

    if check(value):  
        print("Number is Prime:")
    else:
        print("Number is Not Prime:")


if __name__=="__main__":
    main()             
