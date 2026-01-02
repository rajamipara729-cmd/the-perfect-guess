import random
com_num=random.randint(1,50)

user_num = -1
guesses = 1
while(user_num != com_num):
    user_num=int(input("enter a number: "))
    guesses +=1  
    if user_num<com_num:
        print("try to put higher  number")
         
    elif user_num>com_num:
        print("try to put lower number")
       
        
print(f"you gussed correctly the number {com_num} in {guesses} attempts")    
















    

              
