def fibonacci(n):
    a = 0
    b = 1
    
    for i in range(n):
        a, b = b, a + b
        
    return a

def cetakFibonacci(n):
    a = 0
    b = 1
    
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

n = int(input("Masukkan nilai n: "))

print("Fibonacci ke-", n, "adalah:", fibonacci(n))

print("Deret Fibonacci sampai suku ke-", n, ":")
cetakFibonacci(n)