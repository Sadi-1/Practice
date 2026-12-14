print("============ Number ===================")

# in JAVA variable is a name storage location,
# Python variable is a name that refers to an object in memory

count = 100
count_type = type(count)
print(f"count: {count} and count_type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(f"result1: {result1} and result2: {result2}")
