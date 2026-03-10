print('ФИО:'"Воробей Дина Сергеевна")
print('группа:'"090301-ПОВа-о25")
print("\n")
N=int(input('='))
m=0
l=0
if N%10 in [0,2,4,6,8]:
    print('NO')
else:
    for i in range(N+1):
        m=(m*10+1)%N
        l=l+1

        if m==0:
            print('1'*l)
            break
    else:
        print("NO")
    
