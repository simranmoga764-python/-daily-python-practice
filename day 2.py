#now we prepare function topic with *kwargs
def welcome(**name):
    for key,value in name.items():
        print(key,":",value)

    

    
   





welcome(s="simran",p="ravneet",k="aman")
