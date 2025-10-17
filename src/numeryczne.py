from decimal import Decimal
import numpy as np

def main(liczby_input):
    liczby_str = # wczytaj do listy elementy z liczby_input
    # Konwersja do różnych typów
    liczby_float = # [KONWERSJA do float PĘTLA PO liczby_str]
    liczby_decimal = # podobnie Decimal(x)
    liczby_numpy_float32 = # podobnie np.float32(x)
    liczby_numpy_float64 = # podobnie

    # Sumowanie liczb
    suma_float = # policz sumę funkcją sum
    suma_decimal = # podobnie
    suma_numpy_float32 = # podobnie
    suma_numpy_float64 = # podobnie

    # Zwracamy wyniki
    return suma_float, suma_decimal, suma_numpy_float32, suma_numpy_float64

if __name__ == "__main__":
    # Wczytanie liczb od użytkownika przez input()
    liczby_input = input("Podaj liczby zmiennoprzecinkowe oddzielone spacjami: ")
    
    # Wywołanie funkcji main() z przekazanym ciągiem liczb
    suma_float, suma_decimal, suma_numpy_float32, suma_numpy_float64 = main(liczby_input)

    # Wyświetlenie wyników
    print(f"Suma dla float: {suma_float}")
    print(f"Suma dla decimal: {suma_decimal}")
    print(f"Suma dla numpy.float32: {suma_numpy_float32}")
    print(f"Suma dla numpy.float64: {suma_numpy_float64}")
