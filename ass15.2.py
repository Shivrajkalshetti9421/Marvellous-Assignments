EvenCheck = lambda Num :(Num%2==0)

def main():
    Data = [43,28,93,54,66,78]
    #size = int(input("Enter No of elements:"))
    print(Data)


    FData = list(filter(EvenCheck,Data))
    print("Data after Filter:",FData)

if __name__=="__main__":
    main()