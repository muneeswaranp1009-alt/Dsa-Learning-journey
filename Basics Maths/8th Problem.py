'''

Problem 8(Perfect number) question in take u forward


You are given an integer n. You need to check if the number is a perfect number or not.
Return true if it is a perfect number, otherwise, return false.

A perfect number is a number whose proper divisors (excluding the number itself) add up to the number itself.

Example 1:
Input: n = 6

Output: true
Explanation: Proper divisors of 6 are 1, 2, 3.

1 + 2 + 3 = 6.

Example 2:
Input: n = 4

Output: false

Explanation: Proper divisors of 4 are 1, 2.

1 + 2 = 3.

'''

#Solution

def is_perfect(n):
    if n <= 1:
        return False

    total = 1  
    i = 2
    while i * i <= n:
        if n % i == 0:
            total += i
            if i != n // i:   
                total += n // i
        i += 1

    return total == n

print(is_perfect(6))   
print(is_perfect(4))   
print(is_perfect(28))  
