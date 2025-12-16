
list={'1. what is your name':'arbaj','2. why from':'manawar','3. what is your age':'21','4. what is your country':'india'}
# creat dictionary for question keys and answer value 

def quiz():                              # made a user define function
    score=0                              # assign 0 in score variable
    print('Lets start game')
    for i,j in list.items():             # for loop assign key value to dictionary items function
        print(i)
        a=input('enter answer')          # take a user input 
        if(a.lower()==j):                # user input compair to answer
            print('write answer')
            score+=1                     # on write answer +1 in score variable
        else:
            print('wrong answer')        
    
    print('your score :',score)          # print total score   
    


quiz()                                   # calling quiz function.  