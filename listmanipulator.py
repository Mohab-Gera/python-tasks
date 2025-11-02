
nums = input("Enter numbers separated by spaces: ")
my_list = nums.split()
num_list = []

for i in my_list:
    num_list.append(int(i))
    
print(f"Original List : {num_list}")
total = sum(num_list)
print(f"Sum : {total}")
avg = total / len(num_list)
print(f"Average : {avg}")
print(f"Max : {max(num_list)}, Min : {min(num_list)}")
my_set = set(num_list)
unique_values = [ ]
for i in my_set:
    unique_values.append(i)
print(f"Without duplicates : {unique_values}")
unique_values.sort()
print(f"Sorted (asc) : {unique_values}")
even_nums = []
odd_nums = []
for i in unique_values:
    if i % 2 == 0 :
        even_nums.append(i)
    else:
        odd_nums.append(i)
print(f"Even numbers : {even_nums}")
print(f"Odd numbers : {odd_nums}")
