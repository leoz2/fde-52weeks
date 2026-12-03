# 我的第一个 Python 程序
# 第 1 周 · 变量与数据类型
#
# 运行方法：在 VS Code 里点右上角的 ▶ 按钮，或者终端里输入：
#   python week01/hello.py

# ---------- 1. 最基本的输出 ----------
print("Hello, Python!")
print("=" * 40)

# ---------- 2. 变量：给数据起个名字 ----------
# 变量 = 一个盒子，你把值放进去，以后用名字取出来
name = "张建华"
age = 22
height_m = 1.75
is_learning = True

print("名字：", name)
print("年龄：", age)
print("身高：", height_m, "米")
print("正在学习：", is_learning)
print("=" * 40)

# ---------- 3. 四种基本数据类型 ----------
print("name    的类型是", type(name))        # str    字符串
print("age     的类型是", type(age))         # int    整数
print("height_m 的类型是", type(height_m))   # float  小数
print("is_learning 的类型是", type(is_learning))  # bool   布尔
print("=" * 40)

# ---------- 4. f-string：把变量塞进句子里 ----------
# 这个语法你会用整整 52 周，是最常用的一句
intro = f"我是{name}，今年{age}岁，身高{height_m}米。"
print(intro)
print("=" * 40)

# ---------- 5. 类型转换 ----------
# input() 拿到的永远是字符串，要算数必须先转
age_text = "22"          # 这是字符串，不是数字
age_number = int(age_text)   # 转成整数
print("字符串 '22' + 1 =", age_text + "1")   # 拼接，结果是 221
print("整数 22 + 1 =", age_number + 1)       # 计算，结果是 23
print("=" * 40)

# ---------- 6. 一个真正有用的计算 ----------
# 算时薪：月薪 ÷ 21.75 个工作日 ÷ 8 小时
monthly_salary = 4000
hourly = monthly_salary / 21.75 / 8
print(f"月薪 {monthly_salary} 元，时薪约 {hourly:.2f} 元")
# :.2f 的意思是「保留 2 位小数」，以后天天要用

print("=" * 40)
print("第 1 周 hello.py 跑通了。接下来去做 exercises.py。")
