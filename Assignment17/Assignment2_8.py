def display(Num):
    for i in range(1,Num+1):
        for j in range(1,i+1):
            print(j,end="  ")
        print()

def main():
    value = int(input("Enter a Number:"))

    display(value)

if __name__=="__main__":
    main()
