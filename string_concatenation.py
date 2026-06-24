#string concatenation
first_name = "Srikanth"
last_name = "Reddy"
full_name = first_name + " " + last_name
print(full_name)

#string indexing and slicing
course = "Python for Everybody"
print(len(course))
print(course[0])
print(course[-1])
print(course[0:3])
print(course[0:20])
print(course[:20])

#string methods
print(course.upper())
print(course.lower())
print(course.title())
print(course.strip("for "))
print(course.replace("Python", "Java"))
print(course.split())
