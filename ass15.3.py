Checkodd = lambda Num:(Num%2!=0)

def main():
    Data = []
    size = int(input("Enter Num of Elements:"))

    for i in range(size):
        No = int(input())
        Data.append(No)
        print(Data)

    FData = list(filter(Checkodd,Data))  
    print("Data after Filter:",FData)

if __name__=="__main__":
    main()      