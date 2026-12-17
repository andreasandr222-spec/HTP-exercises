"""Ο χρήστης προσπαθεί να μαντέψει έναν αριθμό μεταξύ 1 και 100. Το πρόγραμμα δίνει ανατροφοδότηση
    "Hot" ή "Cold" ανάλογα με το πόσο κοντά είναι η τελευταία προσπάθεια σε σχέση με την προηγούμενη.
    Όταν ο χρήστης βρει τον σωστό αριθμό, εμφανίζεται ένα μήνυμα επιτυχίας μαζί με τον αριθμό των
    προσπαθειών που χρειάστηκαν."""

# Data initialization
TARGET_NUMBER = 42
attempts = 0
prev_diff = 0  # set on the first valid guess

# Data validation, processing, and output
while True:
    guess = int(input("Παρακαλώ εισάγετε τον αριθμό που πιστεύετε ότι είναι ο σωστός (1-100): "))

    if not 1 <= guess <= 100:
        print("Λάθος εισαγωγή. Ο αριθμός πρέπει να είναι μεταξύ 1 και 100.")
        continue

    attempts += 1

    if guess == TARGET_NUMBER:
        print(f"Bingo! Το βρήκες σε {attempts} προσπάθειες.")
        break

    diff = abs(guess - TARGET_NUMBER)
    if attempts > 1:
        print("Hot" if diff < prev_diff else "Cold")
    prev_diff = diff

print("Ευχαριστούμε")