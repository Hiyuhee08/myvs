s = input("성별을 입력하세요. 남/여:")
t = float(input("키를 입력하세요: (m)"))
w = float(input("몸무게를 입력하세요.: (kg)"))

if s == "남":
    sw = t * t * 22
    swc = (w-sw)/sw*100

    if swc <= -10 :
     print("저체중")

    if -10 < swc <= 10 :
     print("정상체중")

    if 10 < swc <= 20 :
     print("과체중")

    if 20 < swc :
     print("비만")

else:
    sw = t*t*21
    swc = (w-sw)/sw*100

    if swc <= -10 :
     print("저체중")

    if -10 < swc <= 10 :
     print("정상체중")

    if 10 < swc <= 20 :
     print("과체중")

    if 20 < swc :
     print("비만")