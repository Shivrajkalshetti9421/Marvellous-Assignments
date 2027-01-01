def display(num):
    for i in range(num , 0,-1):
        print("*"*i)

def main():
    value = int(input("Enter a Number:"))
    display(value)

if __name__=="__main__":
    main()            