total = 0

def menu(a,b):

    if a == "파스타":
        print("파스타 %d개\n" %b, end = "")
        return 12000*b
    
    elif a == "돈가스":
            print("돈가스 %d개\n" %b, end = "")
            return 8000*b
    
    elif a == '소바':
            print("소바 %d개\n" %b, end = "")
            return 8500*b
    
    elif a == "떡볶이":
            print("떡볶이 %d개\n" %b, end = "")
            return 9000*b
    
    elif a == "게":
            print("게 %d개\n" %b, end = "")
            return 30000*b
   
while True:
    m = input('''
    [ 제갈제갈 식당 ]   
    파스타 12000원
    돈가스 8000원
    게 30000원
              
    메뉴를 선택해유 (x를 눌러 마침.) : '''
              )
    

    if m == 'x':
        print('총 결제금액은 %d 입니다.' %total)
        w = int(input('얼마를 넣겠습니까? : '))
        print('거스름돈 : %d' %(w-total))
        break
    
    
    n = int(input("수량 : "))
    total = total + menu(m,n)
    print(total)

print('Don\'t have a good time, Have a great time!!!')
