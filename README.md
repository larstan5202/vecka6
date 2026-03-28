
Jag skapad ett nytt projekt i Pycharm med en tydlig struktur:
- main.py för alla funktioner
- function.py för alla funktioner
- tests/test_function.py för pytest-tester

Denna struktur gör projektet organiserat, lätt att testa och enkelt att redovisa

Jag skapade funktionen is_positive(x) som returnerar True
om talet är positivt och False annars. Jag skrev tre puyest-tester: ett för
positiva tal, ett för noll och ett för negativa tal.
Alla tester passerade, vilket visar att funktionen fungerar korrekt.

JAg skapade funktionen find_max(numbers) som returnerar det
största talet i en lista.
Om listan är tom returnerar funktionen None.
Jag skrev tre pytest-tester: ett för vanlig lista, ett för
negativa tal och ett för ett en tom lista.
Alla tester passerade, vilket visar att funktionen fungerar.
