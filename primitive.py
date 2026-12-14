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
# functions: type() bool() int() str() float()

y = input("Enter a number: ")
print(f"the type of y is: {type(y)}")

result = y.isnumeric()
print(f"the result of y.isnumeric() is: {result}")

# TRUE, FALSE, value
# truth > true 100, -100, "MIt"
# false > false 0, "", none

test_falsy = "" or False or None or 0
print(f"the type of tes_false is: {type(test_falsy)}")

test_truthy = "MIT" and 100 and -100 and True
print(f"the type of test_truthy is: {type(test_truthy)}")
