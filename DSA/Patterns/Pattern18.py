'''
Pattern 18(Alpha-Triangle Pattern) question in take u forward

Given an integer n. You need to recreate the pattern given below for any value of N.
Let's say for N = 5, the pattern should look like as below:

E 
D E 
C D E 
B C D E 
A B C D E

Print the pattern in the function given to you.

'''

#Solution

def pattern18(n):
    for i in range(n):
        
        start = (ord('A')+5-1) - i
        end = (ord('A')+n-1)
        
        for ch in range(start,end + 1):
            print(chr(ch),end='')
        print()
pattern18(5)
