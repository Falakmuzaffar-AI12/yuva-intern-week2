#Q2: Store the names and marks of 10 students in lists and print the topper, the lowest scorer, the class average and how many students scored above average.

names = []
marks = []

for i in range(10):
    name = input(f"Enter name of student {i+1}: ")
    mark = float(input(f"Enter marks of {name}: "))

    names.append(name)
    marks.append(mark)

average = sum(marks) / len(marks)

topper_index = marks.index(max(marks))
lowest_index = marks.index(min(marks))

above_average = 0

for mark in marks:
    if mark > average:
        above_average += 1

print("\n----- CLASS RESULT -----")

print("Topper:", names[topper_index],
      "-", marks[topper_index])

print("Lowest Scorer:", names[lowest_index],
      "-", marks[lowest_index])

print("Class Average:", round(average, 2))

print("Students scoring above average:",
      above_average)
