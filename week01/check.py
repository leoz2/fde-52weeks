# -*- coding: utf-8 -*-
"""
第 1 周自动检查器

用法（在 fde-52 目录下）：
    python week01/check.py
"""

import sys
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("exercises", HERE / "exercises.py")
ex = importlib.util.module_from_spec(spec)

results = []


def check(title, condition, hint=""):
    results.append((title, condition, hint))


try:
    spec.loader.exec_module(ex)
except Exception as e:
    print("❌ exercises.py 没办法运行，先把这个错误解决：")
    print(f"   {type(e).__name__}: {e}")
    sys.exit(1)

# ---------- 逐项检查 ----------
check("1. name 是字符串，且不是空值",
      isinstance(getattr(ex, "name", None), str) and ex.name not in ("", "???"),
      "name = \"你的名字\"，要带引号")

check("2. age 是整数",
      isinstance(getattr(ex, "age", None), int) and not isinstance(getattr(ex, "age", None), bool),
      "age = 22，不要加引号，加了引号就变成字符串了")

check("3. height_m 是小数（float）",
      isinstance(getattr(ex, "height_m", None), float),
      "height_m = 1.75，要有小数点")

check("4. likes_python 是布尔值 True",
      getattr(ex, "likes_python", None) is True,
      "likes_python = True，注意 T 大写、不要加引号")

check("5. city 和 job 都是字符串",
      isinstance(getattr(ex, "city", None), str) and ex.city not in ("", "???")
      and isinstance(getattr(ex, "job", None), str) and ex.job not in ("", "???"),
      "city = \"芜湖\"，job = \"电信外包 光缆维护\"")

check("6. age_from_str 是整数，且等于 22",
      isinstance(getattr(ex, "age_from_str", None), int) and ex.age_from_str == 22,
      "用 int(age_str) 转换")

check("7. intro 是 f-string 拼出来的完整句子",
      isinstance(getattr(ex, "intro", None), str)
      and "我是" in ex.intro and "今年" in ex.intro and "来自" in ex.intro,
      "写成 f\"我是{name}，今年{age}岁，来自{city}。\"")

check("8. hourly 是小数，且约等于 22.99",
      isinstance(getattr(ex, "hourly", None), float) and abs(ex.hourly - 4000 / 21.75 / 8) < 0.01,
      "hourly = monthly / 21.75 / 8")

check("9. is_adult 是布尔值",
      isinstance(getattr(ex, "is_adult", None), bool),
      "is_adult = age >= 18，直接写表达式")

# ---------- 输出结果 ----------
print("=" * 60)
print("第 1 周 · 变量与数据类型 · 检查结果")
print("=" * 60)

passed = 0
for title, ok, hint in results:
    if ok:
        passed += 1
        print(f"✅ {title}")
    else:
        print(f"❌ {title}")
        if hint:
            print(f"   提示：{hint}")

print("-" * 60)
print(f"通过 {passed} / {len(results)}")
print("=" * 60)

if passed == len(results):
    print()
    print("🎉 全部通过。第 1 周的代码部分完成。")
    print("   剩下两件事：")
    print("   1. 把这周的代码提交到 GitHub（第一次提交）")
    print("   2. 写一篇 200 字的学习总结（就是这周你踩了什么坑）")
else:
    print()
    print("还没全过，改完再跑一次。改的过程本身就是学习。")
    sys.exit(1)
