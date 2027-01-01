def display(Num):
    for i in range(Num):
        for j in range(1,Num+1):
            print(j,end=" ")
def main():
    value = int(input("enter a Number:"))

    display(value)
if __name__=="__main__":
    main()            
