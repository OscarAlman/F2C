even_total = []
odd_total = []

for x in range(0,6):
    number = int(input("tell me any numbes of your choice"))
    if number % 2 ==0:
        even_total.append(number)
    else:
        odd_total.append(number)
        
print(sum(even_total))
print(sum(odd_total))
        
