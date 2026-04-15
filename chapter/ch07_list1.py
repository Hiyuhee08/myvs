Name = []

for i in range(0, 10):
    Name.append(input('이름: '))
    

Name.sort()
Number = [1,2,3,4,5,6,7,8,9,10]

for i in range(0, 10) :
    print('%d번 %s' %(Number[i], Name[i]))