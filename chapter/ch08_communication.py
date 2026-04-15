name = input('당신의 챗봇에 이름을 지어주세요. : ')

human = input('당신의 이름을 알려주세요. : ')

word = {
    '뭐하냐' : '니 생각',
    '헐' : '왜 설렜냐?',
    '아니' : 'ㅠㅠ',
    '어' : '사랑해',
    '뭘봐' : '니 얼굴',
    '사랑해' : '우웩',
    '나도' : 'ㅋ 난 아님',
    'ㅋㅋㅋ' : '뭘 쪼개',
    '걍' : 'ㅡㅡ',
    '죽을래' : '현피뜰까',
    '떠' : '허접쉑',

}

while True :
    a = input('나:')
    
    for i in word:

        if a in i:
            print('%s : %s ' %(name, word[a]))
            break
            
    if a not in i :
        print('akfvndtjsdmf rnaogktpdy.')
        continue
    
    if a == 'x':
        print('대화를 종료합니다.')
    
    
