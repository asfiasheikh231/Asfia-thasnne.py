'''
ASFIA THASNEEM
KUB25EEE607
21-08-26
numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print("Even numbers:", even_numbers)

string = "university"

reverse = ""

for i in range(len(string) - 1, -1, -1):
    reverse = reverse + string[i]

print("Original string:", string)
print("Reversed string:", reverse)

numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

total = 0

for num in numbers:
    total = total + num

average = total / len(numbers)

print("Average:", average)

numbers = [-1, 3, 34, -8, -9, 1]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest number:", smallest)

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
list3 = [4, 5, 6, 7]

common = []

for num in list1:
    if num in list2 and num in list3:
        common.append(num)

print("Common elements:", common)

numbers = [3, 10, 12, 54, 75, 89, 25, 23]

for num in numbers:
    if num % 3 != 0:
        print(num)
        
string = "university"

count = 0

for char in string:
    count = count + 1

print("Number of characters:", count)

numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

unique_numbers = list(set(numbers))
unique_numbers.sort()

print("Second smallest element:", unique_numbers[1])

numbers = [-1, 3, 34, -8, -9, 1]

numbers[0], numbers[-1] = numbers[-1], numbers[0]

print(numbers)

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

common = []

for num in list1:
    if num in list2:
        common.append(num)

print("Repeating values:", common)

numbers = [3, 10, 15, 54, 75, 89, 25, 23]

for num in numbers:
    if num % 3 == 0 and num % 5 == 0:
        print(num)
        
numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

smallest = numbers[0]
largest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num
    if num > largest:
        largest = num

print("Smallest element:", smallest)
print("Largest element:", largest)

numbers = [-1, 3, 34, -8, -9, 1]

numbers[0], numbers[2] = numbers[2], numbers[0]

print(numbers)

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

repeating = []

for num in list1:
    if num in list2:
        repeating.append(num)

print("Repeating values:", repeating)

num = int(input("Enter a number: "))

if num % 3 == 0:
    square = num * num
    print("Square:", square)
else:
    print("Number is not divisible by 3")'''