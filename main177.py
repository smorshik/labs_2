n = int(input())
if not(n <= 9999):
    print("error")
else:
    a = n // 1000
    b = (n // 100) % 10
    c = (n // 10) % 10
    d = n % 10
    if a == b and b == c and c == d:
        print("true")
    else:
        print("false")
