def z(c):
    if(c==0):
        return False

    if(c==1):
        return True

    if(c%4==0):
        return z(c/4)
    return False

c = int(input("Enter a number: "))

if(z(c)):
    print("Power of 4")
else:
    print("Not Power of 4")