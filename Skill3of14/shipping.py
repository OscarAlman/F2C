price = 0
plan = ''

weight = float(input('tell me how heavy my parcel is in kg'))

shipping = input('would you like shipping at all')
if shipping == 'yes':
    if weight <= 2 :
        price = price + 3.5
        plan = 'standard'
    elif weight <= 5 and weight > 2:
        price = price + 3
        plan = 'better'
    elif weight > 5:
        price = price + 10
        plan = 'best'
elif shipping == 'no':
    price = price + 0
    plan = 'no shipping'

express_shipping = input('would you like express shipping')

if express_shipping == 'yes':
    price = price + 4

#print(price,'pounds',weight,'kg so the',plan,'shipping plan')
print(f'{price}pounds, {weight} kg so the {plan} shipping plan')
