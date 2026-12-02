'''
Pattern 19(Symmetric Void Pattern) question in take u forward

Given an integer n. You need to recreate the pattern given below for any value of N.
Let's say for N = 5, the pattern should look like as below:

**********
****  ****
***    ***
**      **
*        *
*        *
**      **
***    ***
****  ****
**********
Print the pattern in the function given to you.

'''

#Solution

def pattern19(n):
    
    init_space = 0
    
    for i in range(n):
        for j in range(n-i):
            print('*',end='')
        
        for j in range(init_space):
            print(' ',end='')
            
            
        for j in range(n-i):
            print('*',end='')
        
        print()
        
        init_space +=2
        
    init_space = 2*(n-1)    
        
    for i in range(n):
        for j in range(i+1):
            print('*',end='')
        
        for j in range(init_space):
            print(' ',end='')
            
            
        for j in range(i+1):
            print('*',end='')
            
        print()
            
        init_space -=2

pattern19(5)
