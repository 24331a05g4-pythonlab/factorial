#recursive
print("Recursive factorial function")
y=int(input("Enter a number:"))
def fact(y):
    if y==0:
        return 1
    else:
        return y*fact(y-1)
print("The factorial of ",y,"is",fact(y))

#nonrecursive
print("Non recursive factorial function")
x=int(input("Enter a number:"))
fact=1
for i in range(x,0,-1):
    fact=fact*i
print("The factorial of ",x,"is",fact)


