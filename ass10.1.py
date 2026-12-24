
def MUL(Num):
    Table = []
    for i in range(1, 11):
        Table.append(Num * i)   
    return Table

def main():
    value = int(input("Enter a Number:"))

    Ans = MUL(value)
    print("Table of Number is:", Ans)

if __name__ == "__main__":
    main()
    