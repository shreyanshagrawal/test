a = input("Enter first number:")
b = input("Enter second number:")
a = float(a)
b = float(b)
print("Select operation: + - * / % **")
c = input("Enter operation symbol:")

if c == "+":
    d = a+b
elif c == "-":
    d = a-b
elif c == "*":
    d = a*b
elif c == "/":
    if b == 0:
       d =  "invalid operation"
    else:
        d = a/b
elif c == "%":
    if b == 0:
       d =  "invalid operation"
    else:
        d == a%b
else:
    d == a**b
print(d)





