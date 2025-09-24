m = int(input())
all_students = [input() for i in range(m) for j in range(int(input()))]
students_were_all = []
for i in all_students:
    if all_students.count(i) == m:
        students_were_all.append(i)
print(*sorted(set(students_were_all)), sep='\n')