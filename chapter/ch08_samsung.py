a = {
    '냉장고' : '3층',
    'tv' : '2층',
    '스마트폰' : '1층'
}

b = {
    '구입' : '3열',
    '기술' : '2열',
    '수리' : '1열'
}

c = input('plz you set chat bot\'s name : ')

n = input('what your name? : ')

print('okay %s i\'m %s' %(n, c))

p = input('what thing is troubled in? (냉장고, tv, 스마트폰): ')

for i in a:
    if p in a:
        q = input('what problems you have? (구입, 기술, 수리):')
        for j in b:
            if q in b:
                print('%s의 %s문제는 본사 %s %s에서 해결하세요.' %(p,q,a[p],b[q]))
                break
        if q in b:
            print('다시 써')
            break
        break
    continue
if p not in a:
    print('선택을 다시 해주세요.')