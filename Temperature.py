'''
temp = int(input('tell me what tempreture it is'))
if temp<=65: 
    print('Normal')

if temp<=84 and temp>=65:
    print('warm')
    
if temp>85:
    print('critically hot')

'''


weight = float(input('tell me how heavy my parcel is in kg'))
shipping = input('would you like shipping at all')
express_shipping = input('would you like express shipping')
if express_shipping == True:
    
