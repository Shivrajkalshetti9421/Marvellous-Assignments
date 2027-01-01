def Add(value):
    result = 0
    for i in range(1,value):
        if value %i ==0:
            result += i
    return result

def main():
    
    value = int(input("Enter a Number:"))

    print("Factor of a given Number is:",Add(value))

if __name__=="__main__":
    main()            