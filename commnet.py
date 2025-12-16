positive_words = ["good", "love", "great", "excellent", "amazing", "happy", "nice", "best"]
negative_words = ["bad", "worst", "terrible", "poor", "sad", "angry", "disappointed"]

comments = []

print("Enter comments one by one.")
print("Type 'done' when you finish.\n")


while True:
    comment = input("Enter comment: ")
    if comment.lower() == "done":
        break
    comments.append(comment)

pos = 0
neg = 0
neu = 0

print("\n--- SENTIMENT RESULTS ---")


for c in comments:
    c_low = c.lower()
    found_pos = False
    found_neg = False

    for p in positive_words:
        if p in c_low:
            found_pos = True
            break

    
    for n in negative_words:
        if n in c_low:
            found_neg = True
            break

    
    if found_pos and found_neg:
        result = "NEUTRAL"
        neu += 1
    elif found_pos:
        result = "POSITIVE"
        pos += 1
    elif found_neg:
        result = "NEGATIVE"
        neg += 1
    else:
        result = "NEUTRAL"
        neu += 1

    print(f"{c}  -->  {result}")


print("\n--- SUMMARY ---")
print("Total Comments:", len(comments))
print("Positive:", pos)
print("Negative:", neg)
print("Neutral:", neu)