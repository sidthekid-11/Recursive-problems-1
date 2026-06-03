def x(a):
    if ( a > 0 ):
        last = a%10
        if(a//10 > 0):
            currentn = x((int)(a//10))
            return last * pow(10,len(str(currentn)))+currentn
        return a
    
a = int(input("Enter the number you want reversed: "))
print("The reversed number is:",x(a))