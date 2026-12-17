'''
Problem 7 (Check if the Number is Armstrong) question in take u forward

You are given an integer n. You need to check whether it is an armstrong number or not.
Return true if it is an armstrong number, otherwise return false.

An armstrong number is a number which is equal to the sum of the digits of the number, raised to the power of the number of digits.

Example 1:
Input: n = 153

Output: true
Explanation: Number of digits : 3.

13 + 53 + 33 = 1 + 125 + 27 = 153.

Therefore, it is an Armstrong number.

Example 2:
Input: n = 12

Output: false

Explanation: Number of digits : 2.

12 + 22 = 1 + 4 = 5.

Therefore, it is not an Armstrong number.

'''

#Solution

def arm(n):
    if n<0:
        return False
    if n==0:
        return True
    
    org = n
    
    k = 0
    temp = n
    while temp > 0:
        k += 1
        temp = temp // 10
        
    total = 0
    temp = n
    while temp > 0:
        last_digit = temp % 10
        total += last_digit ** k
        temp = temp // 10

    return total == org

print(arm(153)) 
print(arm(12))  
print(arm(0))
