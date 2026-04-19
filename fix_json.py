import json
import re

# 读取原始文件内容
with open('data.json', 'r', encoding='utf-8') as f:
    content = f.read()

# 修复错误的年份格式：查找 "year": "1840, 这样的模式
# 应该是 "year": 1840,  (不带引号的数字)
# 或者至少是 "year": "1840", (引号闭合)

# 使用正则表达式修复
# 匹配 "year": "数字, 的模式
pattern = r'"year": "(\d{3,4}), '
replacement = r'"year": \1, '
content = re.sub(pattern, replacement, content)

# 写入修复后的内容
with open('data.json', 'w', encoding='utf-8') as f:
    f.write(content)

print("JSON语法修复完成")

# 现在重新读取并验证
try:
    with open('data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    print("JSON验证通过")
except json.JSONDecodeError as e:
    print(f"修复后仍然有JSON错误: {e}")
    # 输出错误位置附近的内容
    lines = content.split('\n')
    error_line = e.lineno
    start = max(0, error_line - 3)
    end = min(len(lines), error_line + 3)
    for i in range(start, end):
        print(f"{i+1}: {lines[i]}")