def cube(X):
    Result = 0
    Result = X*X*X
    return Result

def main():
    value = int(input("Enetr a number:"))
    Ans = cube(value)
    print("cube of the numer is:",Ans)


if __name__ == "__main__":
    main()   