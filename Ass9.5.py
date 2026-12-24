def div(num):
    Result = 0
    if(num %3==0 and num%5==0):
        print("num is dividible by 3 & 5")
    else:
        print("num is not dividble by 3 & 5")
def main():
    value = int(input("enter a num:"))
    Ans = div(value)

    
if __name__ == "__main__":
    main()               
