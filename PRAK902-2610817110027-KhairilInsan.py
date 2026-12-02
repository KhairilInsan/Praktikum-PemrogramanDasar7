grade = list(map(int, input().split()))
grade.sort()

print("Nilai urut :", grade)
print("Tertinggi :", max(grade))
print("Terendah :", min(grade))
print(f"Rata-rata : {sum(grade) / len(grade):.2f}")
