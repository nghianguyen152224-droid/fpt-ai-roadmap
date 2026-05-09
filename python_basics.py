
# 3.1 Variables
name = "Nghia"
age = 30
salary = 1500.5
is_active = True
test_boolean_false = False

# 3.2 Input/Output
# name = input("Nhập tên: ")
# print("Xin chào", name)
# 3.3 If/Else
age = 20
if age >= 18:
    print("Adult")
else:
    print("Minor")

# 3.4 For Loop

for i in range(1, 6):
    print(f"test for : {i}")

# 3.5 While Loop
n = 5
while n > 0:
    print(f"test while :{n}")
    n -= 1

# 3.6 Function
def add(a, b):
    return a + b

print(add(2, 3))

# Bài 1: Tính tổng từ 1 đến n
def sum_to_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total
print(sum_to_n(10))  # 55

# Bài 2: Kiểm tra số nguyên tố
def is_prime(n):
    if(n<2):
        return False
    for i in range(2,n):
        print(f"for 2 to n {i}")
        if n%i==0:
            return False
    return True
print(is_prime(7))

a,b = 0,1
print(f"Phep gan :value cua a la :{a} va value cua b la :{b}")
# Bài 3: Fibonacci
def fibonacci(n):
    a =0
    b=1
    for i in range(0,n):
        print(a)
        temp = b
        b= a+b
        a = temp
        
        
print(fibonacci(10))

#7. Bài tập nâng cao
# Viết chương trình:

# Nhập số n.
# In tất cả số nguyên tố từ 1 đến n.
def printFrom1ToN():
    num = input("Hay nhap so bat ky:")
    for i in range(1,int(num)+1):
        print(f"Cac so tu 1 den {num} la: {i}")
print(printFrom1ToN())
        