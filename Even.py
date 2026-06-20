#Method 1
'''n = int(input("Enter the number: "))
if(n & 1 == 0):
	print("Even")
else:
	print("Odd")'''


#Method 2
'''n = int(input("Enter the number: "))
if(n % 2 == 0):
	print("Even")
else:
	print("Odd")'''

#Method 3
'''n = int(input("Enter the Number: "))
while(n > 1):
	n-=2
if(n == 0):
	print("Even")
else:
	print("Odd")
 '''

#Method 4
n = int(input("Enter the number: "))
if(n // 2 * 2 == n):
    print("Even")
else:
    print("Odd") 