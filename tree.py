# 圣诞树 — 双击运行，或在终端输入 python tree.py
h = 18
print('★'.center(50))
for i in range(h):
    s = list('*' * (i * 2 + 1))
    for j in range(len(s)):
        if (i * 7 + j * 3) % 9 == 0 and i > 2:
            s[j] = 'o'
    print(''.join(s).center(50))
print('|||'.center(50))
print('|||'.center(50))
print('Merry Christmas!'.center(50))
input('\n按回车关闭...')
