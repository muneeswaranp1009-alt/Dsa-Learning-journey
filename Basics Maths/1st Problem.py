'''
Question 1(Count all the numbers in the integer) in take u forward

You are given an integer n. You need to return the number of digits in the number.

The number will have no leading zeroes, except when the number is 0 itself.

Example 1:
Input: n = 4

Output: 1

Explanation: There is only 1 digit in 4.

Example 2:
Input: n = 14

Output: 2

Explanation: There are 2 digits in 14.

'''

#Solution

def counts(n):
    if n==0:
        return 1
    
    count=0
    
    while n>0:
        count+=1
        
        n = n //10
        
    return count

print(counts(4))
print(counts(222))

#Logarthmic Solution

import math

def countss(n):
    if n==0:
        return 1
    
    return int(math.log10(n))+1

print(countss(2222))
