print("<길이 단위를 변환해 줍니다.>")
print()
cm = float(input("바꾸고싶은 길이를 입력하세요. cm: "))
#float(cm) = input("바꾸고싶은 길이를 입력하세요. cm: ")
print()
m = cm * 0.01 #실수값으로 저장
mm = cm * 10
print("입력하신 숫자의 m: " + str(m)) #출력할땐 문자형으로 변환
print("입력하신 숫자의 mm: " + str(mm))

# a += 3 --> a = a + 3
# round(10/3, 2)    10을 3으로 나눈값은 소수점 두자리까지 반올림
# 