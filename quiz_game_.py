questions = [
    ("Python me list kaise banti hai? a) [] b) {} c) ()", "a"),
    ("2 + 3 * 2 kitna hota hai? a) 10 b) 8 c) 7", "b"),
    ("Function banane ke liye konsa shabd? a) fun b) define c) def", "c"),
]

score = 0

for q, ans in questions:
    print("\n" + q)
    user = input("Jawab a/b/c: ").lower()
    if user == ans:
        print("Sahi")
        score += 1
    else:
        print("Galat, sahi jawab", ans)

print("\nScore:", score, "/", len(questions))