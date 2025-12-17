n=int(input("How many terms"))

a,b=0,1
for i in range(n):
    print(a,end="")
    a,b=b,a+b
#The Fibonacci Sequence is a series of numbers starting with 0 and 1, where each succeeding number is the sum of the two preceding numbers. The sequence goes on infinitely. So, the sequence begins as:
#0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, …