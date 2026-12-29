

Count = lambda Num : (Num %2==0)

def main():
    Data= []
    size = int(input("Enter No of Elements:"))

    for i in range(size):
        Num = int(input())
        Data.append(Num)
        print(Data)

    FData = list(filter(Count ,Data))
    print("Data After filter:",len(FData))

if __name__=="__main__": 
    main()