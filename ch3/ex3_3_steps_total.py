"""Ο χρήστης εισάγει τα βήματα της ημέρας και το πρόγραμμα σταματάει όταν δωθεί -1 και
    υπολογίζει το σύνολο των βημάτων και των ημερών."""

# Initialize variables
total_steps = 0
total_days = 0

# Data input
steps = int(input("Εισάγετε τα βήματα της ημέρας (ή -1 για έξοδο): "))

# Data processing and output
while steps != -1:
    total_steps += steps
    total_days += 1
    steps = int(input("Εισάγετε τα βήματα της ημέρας (ή -1 για έξοδο): "))

print(f"Σύνολο βημάτων: {total_steps}")
print(f"Σύνολο ημερών: {total_days}")