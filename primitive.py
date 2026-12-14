print("============ Number ===================")

# in JAVA variable is a name storage location,
# Python variable is a name that refers to an object in memory

count = 100
count_type = type(count)
print(f"count: {count} and count_type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(f"result1: {result1} and result2: {result2}")

print("============ string  ===================")
# Methods: upper() lower() title() strip() split() join() replace() find() count()

course = "Ai python Fullstack"
result3 = type(course)
print(f"the type of course is (1): {result3}")

relust = course.title()
print(f"the title of course is (2): {relust}")

result = course.upper()
print(f"the upper of course is (3): {result}")

result = course.replace("Fullstack", "Data Science")
print(f"the upper of course is (4): {result}")

result = course.upper()
print(f"the upper of course is (5): {result}")

print(course)

print("============ boolean  ===================")
