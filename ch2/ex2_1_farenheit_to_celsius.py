"""Μετατρέπει τη θερμοκρασία από Fahrenheit σε Celsius. Ο χρήστης εισάγει τη θερμοκρασία σε Fahrenheit
   και το πρόγραμμα εμφανίζει τη θερμοκρασία σε Celsius."""

Fahrenheit = int(input("Εισάγετε τη θερμοκρασία σε Fahrenheit: "))   # Ο χρήστης εισάγει τη θερμοκρασία σε Fahrenheit.

Celsius = (Fahrenheit - 32) * 5 // 9   # Ο τύπος μετατροπής από Fahrenheit σε Celsius.

print(Fahrenheit, "βαθμοί Fahrenheit =", Celsius, "βαθμοί Celsius")   # Εκτυπώνει τη θερμοκρασία σε Celsius.