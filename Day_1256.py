


nums = [12, 45, 7, 89, 23, 67, 34]

largest = nums[0]
second_largest = nums[1]

if second_largest > largest:
    largest, second_largest = second_largest, largest

for i in nums:
    if i > largest:
        second_largest = largest
        largest = i

    elif i > second_largest and i != largest:
        second_largest = i

print(f'{largest=}')
print(f'{second_largest=}')