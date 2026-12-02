scores = list(map(int, input().split()))

scores.sort()
average = sum(scores) / len(scores)

print(f"Nilai urut : {scores}")
print(f"Tertinggi : {max(scores)}")
print(f"Terendah : {min(scores)}")
print(f"Rata-rata : {average:.2f}")