"""Ο χρήστης εισάγει τα δευτερόλεπτα και το πρόγραμμα εμφανίζει την αντίστοιχη ώρα, λεπτά και δευτερόλεπτα."""

# Data input
seconds = int(input("Δώσε τα δευτερόλεπτα: "))

# Data processing
hours = seconds // 3600
minutes = (seconds % 3600) // 60
remaining_seconds = seconds % 60

# Data output
print(f"{hours} ώρες, {minutes} λεπτά και {remaining_seconds} δευτερόλεπτα.")