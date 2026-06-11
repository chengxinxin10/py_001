# print('hello')

"""
多行注释
"""

a = 45

print(type(a))



b = 'asdas'

print(type(b))

c = True

print(type(c))

d = 2.654
e = ''
print(type(d))

print(float(a))
print(int(d))
print(bool(a))
print(bool(e))
print(str(a))

height = float(input('身高(cm)：'))
weight = float(input('体重(kg)：'))
bmi = weight / (height / 100) ** 2
print(f'{bmi = :.1f}')
if 18.5 <= bmi < 24:
    print('你的身材很棒！')
elif bmi < 25:
    print('稍微胖了点')
else:
    print("你的身材不太行")

status_code = int(input("状态码："))
# label = ''
match status_code:
    case 400: description = '网络错误'
    case 404: description = '找不到接口'
    case 500: description = '网关失败'
    case _:  # 默认情况，处理未匹配的状态码
        description = '未知状态码'
print('',description)