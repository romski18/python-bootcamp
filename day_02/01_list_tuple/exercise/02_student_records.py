from operator import index

student_names = ("Juan", "Maria", "Joseph")
student_scores = (70, 90, 81)
for student_names, student_scores in zip (student_names ,student_scores):
    print(f"Student {student_names} scored {student_scores} in the exam.")

# TODO: Print the student scores and names in the following format
"""
Student Records:
    Student: Juan scored 70 in the exam.
    Student: Maria scored 90 in the exam.
    Student: Joseph scored 81 in the exam.
"""
#print(f"Student: name scored score in the exam.")


# Challenge: Print the highest scorer
highest_score = max(student_scores)
highest_score_index = index(highest_score)


