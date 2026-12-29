from functools import reduce

Minimum = lambda No1,No2 : min(No1,No2)

def main():
    Data= []
    size = int(input("Enter No of Elements:"))

    for i in range(size):
        Num = int(input())
        Data.append(Num)

    RData = reduce(Minimum ,Data)
    print("Data After Reduce:",RData)

if __name__=="__main__": 
    main()