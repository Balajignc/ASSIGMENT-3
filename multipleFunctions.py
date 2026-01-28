class multipleFunctions():
    def oddEven():
        num=int(input("Enter the name :"))
        if((num%2)==1):
            print("odd Number")
            message="odd Number"
        else:
            print("Even Number")
            message="even number"
            return message
    def BIM():
        BIM=int(input("Enter the BIM  "))
        if(BIM<18.4):
            print("Underweight")
            message="nderweight"
        elif(18.4<=BIM<=26.5):
            print("Normal")
            message="Normal"
        elif(26.5 <=BIM <=30.4): 
            print("Overweight")
            message="Overweight"
        else:
            print("Obese")
            message="Obese"
            return message
        
    