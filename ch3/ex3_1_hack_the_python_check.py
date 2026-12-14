"""Ο χρήστης εισάγει την ηλικία και ο υπολογιστής ελέγχει αν η ηλικία ρου είναι κατάλληλη για το Hack the Python. """

# Data input
age = int(input("Εισάγετε την ηλικία σας: "))

# Data processing and output
is_hack_the_python = 12 <= age <= 17
print("Είναι κατάλληλος για το Hack the Python;" , is_hack_the_python)