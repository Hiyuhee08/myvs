# 힉년 반 번호 이름 
#-----------------
#국어, 영어, 수학
#과학, 사회, 미술
#총점, 평균 {round} (소수점 한 자리 까지)

d = int(input("학년: "))
c = int(input("반: "))
t = int(input("번호: "))
n = input("이름: ")

k = float(input("국어: "))
e = float(input("영어: "))
m = float(input("수학: "))
s = float(input("과학: "))
h = float(input("사회: "))
a = float(input("미술: "))

q = k + e + m + s + h + a
E =  round(q/6,1)

print(str(d) + "학년 " + str(c) + "반 "  + str(t) + "번 " + str(n) + "이름")
print("-" * 35)
print("국어 : " + str(k) + "영어 : " + str(e) + "수학 : "  + str(m))
print("과학 : " + str(s) + "사회 : " + str(h) + "미술 : "  + str(a))
print("-" * 35)
print("총점 : " + str(q) + "평균 : " + str(E))