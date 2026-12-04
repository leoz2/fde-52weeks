# -*- coding: utf-8 -*-
"""
第 2 周自动检查器

用法（在 fde-52 目录下）：
    python week02/check.py

只检查某一个的话：
    python week02/check.py 11
"""

import sys
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("exercises", HERE / "exercises.py")
ex = importlib.util.module_from_spec(spec)

try:
    spec.loader.exec_module(ex)
except Exception as e:
    print("❌ exercises.py 没办法加载，先把这个错误解决：")
    print(f"   {type(e).__name__}: {e}")
    sys.exit(1)


def same(a, b):
    """比较结果，浮点数允许一点点误差"""
    if isinstance(a, float) or isinstance(b, float):
        try:
            return abs(a - b) < 0.01
        except TypeError:
            return False
    return a == b


# ------------------------------------------------------------
# 题库：(编号, 函数名, 中文名, [(参数元组, 期望值), ...], 提示, 组别)
# ------------------------------------------------------------
CASES = [
    ("01", "is_even", "奇偶判断",
     [((4,), "偶数"), ((7,), "奇数"), ((0,), "偶数"), ((1,), "奇数")],
     '用 n % 2 == 0 判断，返回 "偶数" 或 "奇数"', 1),

    ("02", "grade", "成绩转等级",
     [((95,), "A"), ((90,), "A"), ((85,), "B"), ((75,), "C"), ((60,), "D"), ((59,), "不及格")],
     "用 if / elif / else，注意从高到低判断", 1),

    ("03", "is_leap", "闰年判断",
     [((2024,), True), ((1900,), False), ((2000,), True), ((2023,), False)],
     "(year % 4 == 0 and year % 100 != 0) or year % 400 == 0", 1),

    ("04", "max_of_three", "三个数取最大",
     [((3, 9, 5), 9), ((1, 2, 3), 3), ((10, 1, 1), 10),
      ((5, 5, 1), 5), ((5, 1, 5), 5), ((5, 5, 5), 5)],
     "相等的情况也算最大——想想 (5, 5, 1) 你的代码会返回什么", 1),

    ("05", "can_form_triangle", "三角形判断",
     [((3, 4, 5), True), ((1, 2, 10), False), ((2, 3, 5), False), ((5, 5, 5), True)],
     "a+b>c and a+c>b and b+c>a", 1),

    ("06", "tax_rate", "个税分档",
     [((4000,), 0.0), ((5000,), 0.0), ((5001,), 0.1), ((10000,), 0.1),
      ((15000,), 0.2), ((20000,), 0.2), ((25000,), 0.25)],
     "注意边界：5000 是 0.0，10000 是 0.1", 1),

    ("07", "sum_to", "1 到 n 求和",
     [((5,), 15), ((100,), 5050), ((1,), 1), ((0,), 0)],
     "先 total = 0，再 for i in range(1, n+1): total += i", 1),

    ("08", "factorial", "阶乘",
     [((5,), 120), ((0,), 1), ((1,), 1), ((6,), 720)],
     "result = 1，循环乘下去；n=0 时直接是 1", 2),

    ("09", "digit_sum", "各位数字求和",
     [((123,), 6), ((9999,), 36), ((0,), 0), ((10,), 1)],
     "循环：total += n % 10, 然后 n //= 10", 2),

    ("10", "reverse_int", "整数倒过来",
     [((123,), 321), ((1200,), 21), ((7,), 7)],
     "每次把 result = result*10 + n%10", 2),

    ("11", "is_prime", "质数判断",
     [((7,), True), ((9,), False), ((1,), False), ((2,), True), ((17,), True)],
     "1 直接返回 False；从 2 试到 n 的平方根（或直接到 n-1 也行）", 2),

    ("12", "count_char", "数字符出现次数",
     [((("banana", "a")), 3), (("hello", "z"), 0), (("aaa", "a"), 3)],
     "count = 0，遍历每个字符，相等就 +1", 2),

    ("13", "fibonacci", "斐波那契第 n 项",
     [((1,), 1), ((2,), 1), ((7,), 13), ((10,), 55)],
     "a, b = 1, 1，循环 n-1 次：a, b = b, a+b", 2),

    ("14", "sum_of_multiples", "倍数求和",
     [((10, 3), 18), ((10, 5), 15), ((1, 3), 0)],
     "遍历 1..n，能被 k 整除就加上", 2),

    ("15", "bmi", "BMI 计算",
     [((70, 1.75), "22.9"), ((60, 1.6), "23.4")],
     'round(weight / (height ** 2), 1) 再 str()', 3),

    ("16", "hourly_wage", "月薪转时薪",
     [((4000,), 22.99), ((6000,), 34.48)],
     "round(monthly / 21.75 / 8, 2)", 3),

    ("17", "c_to_f", "摄氏转华氏",
     [((0,), 32.0), ((100,), 212.0), ((37,), 98.6)],
     "c * 9 / 5 + 32", 3),

    ("18", "password_strength", "密码强度",
     [(("abc12345",), "强"), (("abcdefgh",), "中"), (("abc123",), "弱")],
     "先判断长度，再判断有没有数字", 3),

    ("19", "calculator", "简易计算器",
     [((6, "+", 3), 9), ((6, "-", 3), 3), ((6, "*", 3), 18),
      ((6, "/", 3), 2.0), ((6, "/", 0), "错误"), ((6, "%", 3), "不支持")],
     "先判断 op 是不是 /，再判断除数是不是 0", 3),

    ("20", "fizzbuzz", "FizzBuzz",
     [((15,), "FizzBuzz"), ((9,), "Fizz"), ((10,), "Buzz"), ((7,), 7)],
     "先判断 15（两个都整除），再判断 3，再判断 5，否则返回 n 本身", 3),
]

# 支持只查某几题：python check.py 11 12
only = set(sys.argv[1:])

groups = {1: "第 1 天 · 条件判断", 2: "第 2 天 · 循环", 3: "第 3 天 · 函数"}
passed_total = 0
all_total = 0
failed_detail = []

current_group = None
for num, fname, cname, cases, hint, group in CASES:
    if only and num not in only:
        continue
    if group != current_group:
        current_group = group
        print()
        print("─" * 64)
        print(f"  {groups[group]}")
        print("─" * 64)

    func = getattr(ex, fname, None)
    all_total += 1

    if func is None:
        print(f"❌ {num} {cname}　—— 找不到函数 {fname}()，是不是改名了？")
        failed_detail.append((num, cname, "函数不存在", hint))
        continue

    ok = True
    first_err = None
    for args, want in cases:
        try:
            got = func(*args)
        except Exception as e:
            ok = False
            first_err = (args, f"运行报错 {type(e).__name__}: {e}", want)
            break
        if not same(got, want):
            ok = False
            first_err = (args, got, want)
            break

    if ok:
        passed_total += 1
        print(f"✅ {num} {cname}")
    else:
        args, got, want = first_err
        argstr = ", ".join(repr(a) for a in args)
        print(f"❌ {num} {cname}")
        print(f"     输入 {fname}({argstr}) → 期望 {want!r}，实际得到 {got!r}")
        failed_detail.append((num, cname, hint, None))

print()
print("=" * 64)
print(f"通过 {passed_total} / {all_total}")
print("=" * 64)

if failed_detail:
    print()
    print("提示：")
    for item in failed_detail:
        print(f"  {item[0]} {item[1]}：{item[2]}")

if passed_total == all_total and all_total > 0:
    print()
    print("🎉 全部通过。第 2 周的代码部分完成。")
    print("   接下来：写 week02/NOTES.md，然后 git 提交推送。")
else:
    print()
    print("还没全过。一天做一组就够，别一次全做。")
    sys.exit(1)
