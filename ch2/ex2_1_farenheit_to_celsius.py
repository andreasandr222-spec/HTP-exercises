"""Μετατρέπει τη θερμοκρασία από Fahrenheit σε Celsius. Ο χρήστης εισάγει τη θερμοκρασία σε Fahrenheit
   και το πρόγραμμα εμφανίζει τη θερμοκρασία σε Celsius."""

# Data input
Fahrenheit = int(input("Εισάγετε τη θερμοκρασία σε Fahrenheit: "))   # Ο χρήστης εισάγει τη θερμοκρασία σε Fahrenheit.

# Data processing
Celsius = (Fahrenheit - 32) * 5 // 9   # Ο τύπος μετατροπής από Fahrenheit σε Celsius.

# Data output
print(Fahrenheit, "βαθμοί Fahrenheit =", Celsius, "βαθμοί Celsius")   # Εκτυπώνει τη θερμοκρασία σε Celsius.