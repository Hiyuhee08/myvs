print("<신나는 롤러코스터 입니다.>")

t = float(input("당신의 키는? (cm)"))
#무조건 str type으로 저장함

if t >= 150:
    print("탑승이 가능합니다.")

elif t < 150:
    print("탑승이 불가합니다.") #우선순위

#else 