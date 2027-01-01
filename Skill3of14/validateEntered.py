def checkType( promptText, promptType ):
   valueEntered= input( promptText)
   if type(valueEntered) != promptType:
       print  (" Error you entered a {type(valueEntered)}  not a {promptType} "  )
       
       

