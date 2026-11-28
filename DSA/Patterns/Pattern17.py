'''
Pattern 17(Palindromic Letter Pyramid) question in take u forward

Given an integer n. You need to recreate the pattern given below for any value of N.
Let's say for N = 5, the pattern should look like as below:

    A
   ABA
  ABCBA
 ABCDCBA
ABCDEDCBA
Print the pattern in the function given to you.

'''

#Solution

def pattern17(n):
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end="")
            
        ch = ord('A')
        break_point = (i*2+1)//2
            
        for j in range(2*i+1):
            print(chr(ch),end="")
            
            if j<= break_point:
                ch += 1
            else:
                ch -=1
                
        for j in range(n-i-1):
            print(" ",end="")
        print()
        
pattern17(5)
