def divisible(A):
    if (A%3==0 and A%5==0):
        print("number is divisible by 3 and 5")
    elif A%5==0:
        print("number is divisible by 5")
    elif A%3==0:
        print("number is divisible by 3")    
    else:
        print("number is not divisible by 3 or 5")
def main():
    A=int(input("enter the number:"))
    divisible(A)
if __name__ =="__main__":
    main()