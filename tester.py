import geo.utils as utils

# 피타고라스 함수 테스트
a, b = 3, 4
c = utils.pythagoras(a, b)

# 원 넓이 함수 테스트
r = 10
area = utils.circle(r)

# [중요] 자동 채점기가 기대하는 출력 형식으로 수정
print(f"c = {c}")
print(f"area = {area}")