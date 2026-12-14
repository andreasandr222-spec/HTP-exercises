"""Ο χρήστης εισάγει έναν ακέραιο αριθμό και το πρόγραμμα εμφανίζει αντίστροφη μέτρηση από τον αριθμό αυτόν μέχρι το 0."""

# Data input
number = int(input("Από πού ξεκινά η αντίστροφη μέτρηση: "))

# Data processing and output
i = number
while i > 0:
    print(i, end=" ")
    i -= 1

print("Εκκίνηση!")