weather = {
    '서울' : '23도',
    '대전' : '24도',
    '대구' : '26도',
    '부산' : '24도',
    '인천' : '25도'
}

city = input('온도를 알고싶은 도시: ')

for i in weather :
    if city in i:
        temperature = weather[city]
        print('지금 %s의 온도는 %s 입니다.' %(city, temperature))
        break
        
    elif city not in weather :
        print('입력하신 도시의 정보는 없습니다.')
        break