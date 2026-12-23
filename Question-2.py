# Dictionary Operations in Python: Merging Two Dictionaries

dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'d': 4, 'e': 5}

def merge():
    merged = {**dict1, **dict2}
    return merged

print("First dictionary:", dict1)
print("Second dictionary:", dict2)
print("Merged dictionary:", merge())
