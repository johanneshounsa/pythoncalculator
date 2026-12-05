value = ""


while value == "" :
                input_value = input("enter a value : ")
                try :
                      value = float(input_value)
                       
                except :
                    
                        print("please enter a valid value .")  
                           
operation = ""
while  operation == "" :
                        input_operation = input("enter a value : (+ , -, *, %) : ")
                        
                        if input_operation == "+" :
                              operation = "+"
                        elif input_operation == "-" :
                              operation = "-"
                        elif input_operation == "*" :
                              operation = "*" 
                        elif input_operation == "%" :
                              operation = "%"
                        else :
                              print ("enter a value operation")
                              
                              
                              
new_value = ""

while new_value == "":

    input_new_value = input("enter a new value : ")

    try:
        new_value = float(input_new_value)

    except:
        print("enter a valid value")
        
        
        
if operation == "+" :
      result = value + new_value
      
elif operation == "-" :
            result = value-new_value
elif operation == "*" :
            result = value * new_value
elif operation == "%" :
            result = value % new_value
            
print(result)

# continue_operation = input("continuez? (oui /non)? : ")

                  
                           
                             
                      
                            
                    
                       
                       
                       
                       
                    
                                                   