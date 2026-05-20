
sum = 0 
count = 0
for i in range (1,8):
    revenue = int(input(f'nhập doanh thu ngày {i}: '))
    sum += revenue 
    medium = sum / 7

    if revenue >= 5000000: 
        count += 1 

print(f'tổng doanh thu: {sum} ')
print(f'doanh thu trung bình: {medium}')
print(f'số ngày đạt doanh thu mục tiêu (>= 5000000) : {count} ngày')