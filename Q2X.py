def chkgreater(a, b):
    if a>b:
        print("A is greater than B")
    else:
        print("B is greater than A")
def main():
    A=int(input("enter the value of A:"))
    B=int(input("enter the value of B:"))
    chkgreater(A,B)
if __name__ =="__main__":
    main()