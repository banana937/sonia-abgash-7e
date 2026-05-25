# 1. Логічні операції в Python

print(4 * 8 == 32)          # True
print(10 > 5)               # True
print(7 <= 3)               # False
print(9 != 4)               # True
print('a' in 'apple')       # True
print(5 not in [0, 2, 4])   # True

# 2. Перетворення логічних значень

x = str(10 > 7)
print(x)                    # True

x = float(21 <= 1)
print(x)                    # 0.0

x = str(25 <= 5 * 5)
print(x)                    # True

# 3. Приклади логічних операторів

# NOT
print(not(5 > 2))           # False
print(not(3 == 7))          # True

# AND
print(4 > 2 and 7 > 3)      # True
print(5 < 2 and 8 > 1)      # False

# OR
print(3 > 7 or 10 > 5)      # True
print(1 > 4 or 2 > 8)       # False

# 4. Послідовність виконання операторів

print(2 > 4 and 45 > 3)     # False

print(int(67 > -4) + 7 * int(0 < 2**3))  # 8

print(3 < 0 or ("a" in "b, c, d"))       # False

print(5 not in (0, 2, 4, 6, 8))          # True