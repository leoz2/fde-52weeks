# -*- coding: utf-8 -*-
"""
第 2 周练习 · 条件判断、循环、函数

规则：每个函数下面写着 docstring（三个引号里的说明）和例子。
      把 return None 换成你的代码。

本周开始，每一题都是一个「函数」——
函数就是给一段逻辑起个名字，以后用名字就能调用它。

运行检查（在 fde-52 目录下）：
    python week02/check.py

分三天做，别一天干完：
    第 1 天：01 - 07
    第 2 天：08 - 14
    第 3 天：15 - 20
"""


# ============================================================
# 第 1 天：条件判断（if / elif / else）
# ============================================================

# ---- 01 -----------------------------------------------------
# 返回 n 是偶数还是奇数
# 例：is_even(4) → "偶数"    is_even(7) → "奇数"
def is_even(n):
    if n%2==0:
        return"偶数"
    else:
        return"奇数"

# ---- 02 -----------------------------------------------------
# 成绩转等级
#   >= 90 → "A"
#   >= 80 → "B"
#   >= 70 → "C"
#   >= 60 → "D"
#   其余   → "不及格"
# 例：grade(95) → "A"    grade(59) → "不及格"
def grade(score):
   if score>=90:
       return"A"
   elif score>=80:
       return"B"
   elif score>=70:
       return"C"
   elif score>=60:
       return"D"
   else:
       return"不及格"


# ---- 03 -----------------------------------------------------
# 判断闰年
# 规则：能被 4 整除 且 不能被 100 整除，或者能被 400 整除
# 例：is_leap(2024) → True    is_leap(1900) → False
def is_leap(year):
    if year%4==0 and year%100!=0 or year%400==0:
        return True
    else:
        return False

# ---- 04 -----------------------------------------------------
# 返回三个数里最大的那个（不许用 max()，自己写 if）
# 例：max_of_three(3, 9, 5) → 9
def max_of_three(a, b, c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c


# ---- 05 -----------------------------------------------------
# 判断三条边能不能构成三角形
# 规则：任意两边之和大于第三边
# 例：can_form_triangle(3, 4, 5) → True    can_form_triangle(1, 2, 10) → False
def can_form_triangle(a, b, c):
    if a+b>c and a+c>b and b+c>a:
        return True
    else:
        return False


# ---- 06 -----------------------------------------------------
# 简化版个税税率（按月收入分档，返回小数）
#   <= 5000        → 0.0
#   5000 到 10000  → 0.1     （含 10000）
#   10000 到 20000 → 0.2     （含 20000）
#   20000 以上     → 0.25
# 例：tax_rate(4000) → 0.0    tax_rate(15000) → 0.2
def tax_rate(income):
    if income<=5000:
        return 0.0
    elif income<=10000:
        return 0.1
    elif income<=20000:
        return 0.2
    else:
        return 0.25


# ---- 07 -----------------------------------------------------
# 用循环算 1 + 2 + 3 + ... + n（不许用公式 n*(n+1)//2）
# 例：sum_to(5) → 15    sum_to(100) → 5050
def sum_to(n):
    total=0
    for i in range(1,n+1):
        total+=i
    return total


# ============================================================
# 第 2 天：循环（for / while）
# ============================================================

# ---- 08 -----------------------------------------------------
# 算 n 的阶乘：5! = 5*4*3*2*1 = 120
# 规定 0 的阶乘是 1
# 例：factorial(5) → 120    factorial(0) → 1
def factorial(n):
    total=1
    for i in range(1,n+1):
        total*=i
    return total


# ---- 09 -----------------------------------------------------
# 把一个整数的各位数字加起来
# 例：digit_sum(123) → 6    digit_sum(9999) → 36
# 提示：可以用 % 10 取最后一位，用 // 10 去掉最后一位
def digit_sum(n):
    total=0
    while n>0:
        total+=n%10
        n//=10
    return total


# ---- 10 -----------------------------------------------------
# 把一个正整数倒过来
# 例：reverse_int(123) → 321    reverse_int(1200) → 21
def reverse_int(n):
    rev=0
    while n>0:
        rev=rev*10+n%10
        n//=10
    return rev


# ---- 11 -----------------------------------------------------
# 判断是不是质数（只能被 1 和它自己整除）
# 1 不是质数
# 例：is_prime(7) → True    is_prime(9) → False
def is_prime(n):
    if n<=1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True

# ---- 12 -----------------------------------------------------
# 数一个字符串里，某个字符出现了几次
# 不许用 s.count()
# 例：count_char("banana", "a") → 3    count_char("hello", "z") → 0
def count_char(s, ch):
    total=0
    for i in s:
        if i==ch:
            total+=1
    return total


# ---- 13 -----------------------------------------------------
# 返回斐波那契数列的第 n 项（从 1 开始数）
# 数列：1, 1, 2, 3, 5, 8, 13 ...
# 第 1 项是 1，第 2 项是 1，第 3 项是 2
# 例：fibonacci(1) → 1    fibonacci(7) → 13
def fibonacci(n):
    fib=[1,1]
    for i in range(2,n):
        fib.append(fib[i-1]+fib[i-2])
    return fib[n-1]


# ---- 14 -----------------------------------------------------
# 求 1 到 n 之间，所有能被 k 整除的数之和
# 例：sum_of_multiples(10, 3) → 18   （3+6+9）
def sum_of_multiples(n, k):
    total=0
    for i in range(1,n+1):
        if i%k==0:
            total+=i
    return total


# ============================================================
# 第 3 天：函数（把前面学的东西组合起来用）
# ============================================================

# ---- 15 -----------------------------------------------------
# 算 BMI = 体重(kg) / 身高(m) 的平方
# 返回保留 1 位小数的字符串，例如 "22.9"
# 提示：用 round(x, 1) 再转成 str
# 例：bmi(70, 1.75) → "22.9"
def bmi(weight_kg, height_m):
    return None


# ---- 16 -----------------------------------------------------
# 月薪换算时薪：月薪 ÷ 21.75 ÷ 8，保留 2 位小数
# 例：hourly_wage(4000) → 22.99
def hourly_wage(monthly):
    return None


# ---- 17 -----------------------------------------------------
# 摄氏度转华氏度：F = C * 9 / 5 + 32
# 例：c_to_f(0) → 32.0    c_to_f(100) → 212.0
def c_to_f(c):
    return None


# ---- 18 -----------------------------------------------------
# 密码强度检查
#   长度 >= 8 且 含有数字 → "强"
#   长度 >= 8 但没数字     → "中"
#   长度 < 8               → "弱"
# 提示：判断有没有数字，可以遍历字符看 in "0123456789"
# 例：password_strength("abc12345") → "强"
#     password_strength("abcdefgh") → "中"
#     password_strength("abc123") → "弱"
def password_strength(pwd):
    return None


# ---- 19 -----------------------------------------------------
# 简易计算器
# op 是 "+"、"-"、"*"、"/" 之一
# 除以 0 返回字符串 "错误"
# 其他不支持的操作符返回 "不支持"
# 例：calculator(6, "+", 3) → 9    calculator(6, "/", 0) → "错误"
def calculator(a, op, b):
    return None


# ---- 20 -----------------------------------------------------
# FizzBuzz（面试最爱考的入门题）
#   能被 3 和 5 同时整除 → "FizzBuzz"
#   只被 3 整除         → "Fizz"
#   只被 5 整除         → "Buzz"
#   都不是              → 返回这个数字本身（注意：返回 int，不是字符串）
# 例：fizzbuzz(15) → "FizzBuzz"    fizzbuzz(9) → "Fizz"
#     fizzbuzz(10) → "Buzz"        fizzbuzz(7) → 7
def fizzbuzz(n):
    return None


if __name__ == "__main__":
    print("练习文件加载成功。去运行：python week02/check.py")
