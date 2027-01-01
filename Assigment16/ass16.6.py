def Check(No):
    if(No>0):
        print("positive")
    elif(No==0):
        print('zero')
    else:
        print("negative:")
def main():
    value = int(input("Enter a number"))               

    Check(value)

if __name__=="__main__":
    main()    