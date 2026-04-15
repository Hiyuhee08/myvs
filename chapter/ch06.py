#전역변수 전체적으로 적용되는 함수

def 음료수(drink, price):
    if drink == "사이다" :
        print("사이다 %d 개" %price, end = " ")
        return 1000*price
    
    elif drink == "콜라" :
        print("콜라 %d 개" %price, end = " ")
        return 1200*price
    
    elif drink == "물" :
        print("물 %d 개" %price, end = " ")
        return 500*price
    

choice = input("콜라 사이다 물중에 택 1 : ")
num = int(input("몇개 구매? :"))
print(str(음료수(choice, num))+ "원 입니다.")