from functools import reduce

Product = lambda No1,No2 : (No1*No2)

def main():
    Data= []
    size = int(input("Enter No of Elements:"))

    for i in range(size):
        Num = int(input())
        Data.append(Num)
        print(Data)

    RData = reduce(Product ,Data)
    print("Data After Reduce:",RData)

if __name__=="__main__": 
    main()