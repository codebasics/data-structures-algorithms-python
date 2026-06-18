max = int(input("Enter max number: "))

odd_numbers = []

for i in range(1, max):
    if i % 2 == 1:
        odd_numbers.append(i)

print("Odd numbers: ", odd_numbers)

'''
#Without for loop
num=int(input("Enter Number:"))
odd_list=list(range(1,num+1,2))
print(odd_list)
'''
