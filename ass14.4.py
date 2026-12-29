Minimum = lambda No1,No2 : (No1 if No1<No2 else No2)

def main():
    value1 = int(input("Enter first Number :"))
    value2 = int(input("Enter Second Number:"))

    print("Minimum number is:",Minimum(value1,value2))

if __name__=="__main__":
    main()    
