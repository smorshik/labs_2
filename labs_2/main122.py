print('введіть 5 чисел:')
a = int(input(""))
b = int(input(""))
c = int(input(""))
d = int(input(""))
e = int(input(""))
if a > 0:
    a = 1
else:
    a = 0
if b > 0:
    b = 1
else:  
    b = 0
if c > 0:
    c = 1
else:
    c = 0
if d > 0:
    d = 1
else:
    d = 0
if e > 0:
    e = 1
else:
    e = 0
print('кількість додатніх чисел:', a + b + c + d + e)