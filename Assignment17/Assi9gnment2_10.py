def sum_digit(Num):
    n = abs(Num)
    total = 0
    while n>0:
        total +=n%10
        
    return total
def main():
    user = int(input("Enter The Number:"))
    print(sum_digit(user))

if __name__=="__main__":
    main()    