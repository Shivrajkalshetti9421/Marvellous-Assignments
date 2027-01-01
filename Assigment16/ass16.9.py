def Even(No):
    return No %2==0

def main():
    Num = []

    for i in range(1,21):
        if Even (i):
            Num.append(i)
    print("Output is:",Num)        

if __name__=="__main__":
    main() 