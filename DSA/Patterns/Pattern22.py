'''
Pattern 22() question in take u forward


Given an integer n. You need to recreate the pattern given below for any value of N.
Let's say for N = 5, the pattern should look like as below:

5 5 5 5 5 5 5 5 5 
5 4 4 4 4 4 4 4 5 
5 4 3 3 3 3 3 4 5 
5 4 3 2 2 2 3 4 5 
5 4 3 2 1 2 3 4 5 
5 4 3 2 2 2 3 4 5 
5 4 3 3 3 3 3 4 5 
5 4 4 4 4 4 4 4 5 
5 5 5 5 5 5 5 5 5

Print the pattern in the function given to you.

'''

#Solution

# Pattern 22: The Number Pattern (Concentric Number Square)
def pattern22(n):
    for i in range(2*n-1):
        for j in range(2*n-1):
            top = i
            left = j
            bottom = (2*n-2) - i
            right = (2*n-2) - j
            
            print(n - min(top,bottom,left,right), end='')
            
        print()
        
pattern22(5)
