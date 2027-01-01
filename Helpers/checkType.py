


def userValideInput(promptString,expectedType):
    InputIsNoGood=True
    while InputIsNoGood:
        userInput=input(promptString)        
        try:
            if expectedType == "str":
                 userInput=  str(userInput)
                 InputIsNoGood = False
            if expectedType == "int":
                 userInput=  int(userInput)
                 InputIsNoGood = False
            if expectedType == "float":
                userInput= float(userInput)
                InputIsNoGood = False
        except:
            typeEnteredwas =type(userInput)
            print(f" Error type expected is {expectedType} you entered {typeEnteredwas}")
            print( " Error enter again")   
    
       
    return userInput


if __name__ == "__main__":
    userValideInput("Enter a number float ", "float")

    
      