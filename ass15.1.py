squqre = lambda Num :(Num**2)

def main():
    Data = []
    size = int(input("Enter the elements:"))

    for i in range(size):
        Num = int(input())
        Data.append(Num)
        print(Data)

    MData = list(map(squqre,Data))
    print("Data after Map:",MData)

if __name__=="__main__":
    main()         