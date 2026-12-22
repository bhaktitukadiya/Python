import numpy as np

student=np.array(["John", "Alice", "Bob"])
subject=np.array(["Math", "Science", "History", "Art"])

marks=np.array([[85, 90, 78, 92],
                [88, 76, 95, 89],
                [76, 92, 88, 85]])

print(np.ndim(student))  # Output: 1
print(np.ndim(subject))  # Output: 1
print(np.ndim(marks))  # Output: 2

print(student.shape)  # Output: (3,)
print(subject.shape)  # Output: (4,)
print(marks.shape)  # Output: (3, 4)

print(student.size)  # Output: 3
print(subject.size)  # Output: 4    
print(marks.size)  # Output: 12

sub_highest_marks = np.max(marks, axis=1)

# for i in range(len(student)):
#     highest = sub_highest_marks[i]

#     for j in range(len(subject)):
#         if marks[i][j] == highest:
#             print(student[i], subject[j], highest)


print("============Highest Marks in Each Subject============")
for i in range(len(student)):
    print(f"Student Name : {student[i]}, Sub : {subject[np.argmax(marks[i])]}, Highest Marks: {sub_highest_marks[i]}")

print("============Average Marks of Each Student============")
avg_marks = np.mean(marks, axis=1)
for i in range(len(student)):
    print(f"Student Name : {student[i]}, Average Marks: {avg_marks[i]}")

print("============Lowest Marks of Each Student============")
low_marks = np.min(marks, axis=1)
for i in range(len(student)):
    print(f"Student Name : {student[i]}, Subject : {subject[np.argmin(marks[i])]}, Lowest Marks: {low_marks[i]}")