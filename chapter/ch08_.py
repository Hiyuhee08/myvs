#리스트는 대괄호 딕셔너리는 중괄호

inf = {
    'name' : '제갈유희',
    'city' : 'Daejeon',
    'age' : '18'
}

print(inf['city'])



local = {1:'서울', 2:'대전', 3:'대구'}
local [4] = '여수'

print(local)



id = {'나이':18, '키':158, '몸무게':52}
del id ['몸무게']

print(id)



temp = {'서울':29, '대전':30, '대구':32}
print(temp)

temp['대전'] = 29
print(temp)



stu = {'제갈유희':'대전', '박민규':'대전'}
print('박민규' in stu) #in은 stu라는 딕셔너리 안에 키가 있는지 확인
print('유호' in stu)


