def y(b):
    if len(b)==1:
        return b[0]
    fc = b[0]
    return y(b[1:]) + fc
b = input("Enter a string: ")
print("The reversed string is:",y(b))