def calc(c):
    a,b= map(int,c.split())
    if a >0 and b >0:
        return(a+b)
    if a<0 and b <0:
        return(a*b) 
    return(max(a,b))
print(calc(input()))
