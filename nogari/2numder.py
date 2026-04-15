#아아아아아아아아아아아아아악
#숫자 받기
#받은 숫자를 2로 나눈값에 나머지는 리스트에 추가
#몫을 2로 나누고 나머지 리스트에 추가하고 계속 '반복'(여기가 문제) 몫이 0될떄까지
#리스트 출력

n = int(input('숫자 : '))
x,y = divmod('n , 2')
arr = []

while True:
    if n/2 == 0:
        print(arr)
    else:
        x, y = divmod('n, 2')
        arr.append(y)
        n = x

