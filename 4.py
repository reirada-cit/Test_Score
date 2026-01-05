name = input("Enter student's name: ")
test_score = int(input("Enter a test score: "))

if 80 <= test_score <= 100:
    grade = "A"
    result = "PASS"
elif 60 <= test_score < 80:
    grade = "B"
    result = "PASS"
elif 40 <= test_score < 60:
    grade = "C"
    result = "PASS"
elif 20 <= test_score < 40:
    grade = "D"
    result = "PASS"
elif 10 <= test_score < 20:
    grade = "E"
    result = "PASS"
elif 0 <= test_score < 10:
    grade = "F"
    result = "FAIL"
else:
    grade = None
    result = "Invalid score"

print("\n--- Student Result ---")
print("Name:", name)
if grade:
    print("Grade:", grade)
print("Result:", result)
