scores = {"Alice": 85, "Bob": 70, "Charlie": 95, "David": 60}
passes = {}
threshold = 75

for name, score in scores.items():
    if score >= threshold:
        passes[name] = score

print(passes.items())