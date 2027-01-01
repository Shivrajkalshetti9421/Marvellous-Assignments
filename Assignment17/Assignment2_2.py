def display(num):
    row = "*"* num
    for i in range(num):
        print(row)

def main():
    value = int(input("Enter a Number:"))
    display(value) 

if __name__=="__main__":
    main()           