#This code swaps three numbers entered by the user 
num_1 = int(input("Enter a number:"))
num_2 = int(input("Enter a number:"))
num_3 = int(input("Enter a number:"))

print("The number sequence entered is", num_1,num_2,num_3)

num_1,num_2,num_3 = num_3,num_1,num_2 

print("The number sequence after being swapped is", num_3,num_1,num_2)