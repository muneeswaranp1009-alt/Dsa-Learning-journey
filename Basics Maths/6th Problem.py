'''

Problem 6(Factorial of a given number) question in take u forward

You are given an integer n. Return the value of n! or n factorial.
Factorial of a number is the product of all positive integers less than or equal to that number.

Example 1:
Input: n = 2

Output: 2

Explanation: 2! = 1 * 2 = 2.

Example 2:
Input: n = 0

Output: 1

Explanation: 0! is defined as 1.

'''

# Solution

def fac(n):
    factor = 1
    for i in range(1,n+1):
        factor = factor*i
    return factor
print(fac(4))
