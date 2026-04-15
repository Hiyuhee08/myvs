#1000  0.73$
#US = krw* 0.00073
# JP = krw* 0.10655
# Y = krw* 0.00522

print("환율 계산기 입니다.")
print()
w = float(input("한국 돈을 원 단위로 입력하세요 :"))
print()
D = w*0.00073
Y = w* 0.005
J = w* 0.106
print("미국 : " + str(D) + "달러")
print("일본 : " + str(J) + "엔")
print("중국 : " + str(Y) + "위엔")