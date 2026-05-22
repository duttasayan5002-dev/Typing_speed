import time

# Typing Speed Calculator
print("=" * 50)
print("        TYPING SPEED CALCULATOR")
print("=" * 50)

# Sample text
text = "Python programming is fun and easy to learn."

print("\nType the following sentence exactly:")
print(f"\n{text}")

input("\nPress Enter when you are ready...")

# Start timer
start_time = time.time()

# User input
typed_text = input("\nStart typing: ")

# End timer
end_time = time.time()

# Time taken
time_taken = end_time - start_time

# Calculate words per minute
word_count = len(typed_text.split())
wpm = (word_count / time_taken) * 60

# Accuracy calculation
correct_chars = 0
for i in range(min(len(text), len(typed_text))):
    if text[i] == typed_text[i]:
        correct_chars += 1

accuracy = (correct_chars / len(text)) * 100

# Feedback
if wpm >= 40:
    feedback = "Excellent!"
elif wpm >= 25:
    feedback = "Good Job!"
else:
    feedback = "Keep Practicing!"

# Results
print("\n" + "=" * 50)
print("RESULTS")
print("=" * 50)
print(f"Time Taken : {time_taken:.2f} seconds")
print(f"Typing Speed: {wpm:.2f} WPM")
print(f"Accuracy   : {accuracy:.2f}%")
print(f"Feedback   : {feedback}")
print("=" * 50) 