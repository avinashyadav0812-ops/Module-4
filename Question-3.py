# Dictionary - Sort a Dictionary by Keys and Values

my_dict = {
    'banana': 'yellow',
    'apple': 'red',
    'grape': 'purple',
    'cherry': 'crimson'
}

sorted_by_keys = dict(sorted(my_dict.items()))
sorted_by_values = dict(sorted(my_dict.items(), key=lambda item: item[1]))

print("Original Dictionary:")
print(my_dict)
print("Sorted by Keys:")
print(sorted_by_keys)
print("Sorted by Values:")
print(sorted_by_values)
