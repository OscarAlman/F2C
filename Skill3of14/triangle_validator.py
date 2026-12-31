a = int(input('tell me how long side one is'))
b = int(input('tell me how long side two is'))
c = int(input('tell me how long side three is'))

if a + b > c and a + c > b and b + c > a:
    print('this is a scalene or isosceles or equilateral triangle')
elif a + b < c or a + c < b or b + c < a:
    print('this is not a scalene or isosceles or equilateral triangle')
 
print('side a', a)
print('side b', b)
print('side c', c)