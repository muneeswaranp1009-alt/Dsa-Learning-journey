'''

Problem(Palindrome Number) question in take u forward

You are given an integer n. You need to check whether the number is a palindrome number or not.
Return true if it's a palindrome number, otherwise return false.

A palindrome number is a number which reads the same both left to right and right to left.

Example 1:
Input: n = 121

Output: true

Explanation: When read from left to right : 121.

When read from right to left : 121.

Example 2:
Input: n = 123

Output: false

Explanation: When read from left to right : 123.

When read from right to left : 321.

'''

#Solution

def palin(n):
    if n<0:
        False
    rev=0
    org = n
    while n>0:
        ld = n%10
        rev = (rev*10)+ld
        n = n//10
    return rev==org
print(palin(2342))
print(palin(2332))
