
total_tries = 0
pin = 1384

value2 = int(input("tell me your pin "))

while value2 != pin:

    total_tries = total_tries + 1 
    
    
    if total_tries == 10:
        print("too many tries ")
        break
    
    
    value2 = int(input("wong go again "))
    
if value2 == pin:
    print("all done")






























