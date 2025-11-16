# [cite: 444]
import math

# [cite: 451]
def pythagoras(a, b):
    # [cite: 454, 458]
    c = math.sqrt(a**2 + b**2)
    return c

# [cite: 465]
def circle(r):
    # 
    # 강의 자료에는 math.pi * r * 2 (원의 둘레)로 되어 있으나,
    # 주석과 변수명이 'area'(넓이)를 요구하므로
    # 원의 넓이 공식인 pi * r^2 (pi * r**2)로 수정했습니다.
    area = math.pi * r**2
    # [cite: 470]
    return area