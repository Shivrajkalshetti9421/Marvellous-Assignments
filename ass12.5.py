
def check(No):
    Numbers = []
    result = 0
    for i in range(No, 0, -1):
        Numbers.append(i)
    return Numbers

def main():
    value = int(input("Enter a num:"))

    Ans = check(value)
    print("Reverse order:", Ans)

if __name__ == "__main__":
    main()