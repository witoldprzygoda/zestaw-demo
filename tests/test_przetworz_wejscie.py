from src.main import przetworz_wejscie


def test_wzorzec_1():
    wejscie = ""  # tutaj wpisz wejscie
    expected_lista = []  # tutaj wpisz oczekiwana liste
    expected_liczba = 0  # tutaj wpisz oczekiwana liczbe
    wynik_lista, wynik_liczba = przetworz_wejscie(wejscie)
    assert wynik_lista == expected_lista
    assert wynik_liczba == expected_liczba


def test_wzorzec_2():
    wejscie = "   "  # whitespace only
    expected_lista = []
    expected_liczba = 0
    wynik_lista, wynik_liczba = przetworz_wejscie(wejscie)
    assert wynik_lista == expected_lista
    assert wynik_liczba == expected_liczba


def test_wzorzec_3():
    wejscie = "Hello"  # single word, should be lowercased
    expected_lista = ["hello"]
    expected_liczba = 1
    wynik_lista, wynik_liczba = przetworz_wejscie(wejscie)
    assert wynik_lista == expected_lista
    assert wynik_liczba == expected_liczba


def test_wzorzec_4():
    wejscie = " a, b ,C "  # spaces around items and mixed case
    expected_lista = ["a", "b", "c"]
    expected_liczba = 3
    wynik_lista, wynik_liczba = przetworz_wejscie(wejscie)
    assert wynik_lista == expected_lista
    assert wynik_liczba == expected_liczba


def test_wzorzec_5():
    wejscie = "a,,,b"  # multiple consecutive commas
    expected_lista = ["a", "b"]
    expected_liczba = 2
    wynik_lista, wynik_liczba = przetworz_wejscie(wejscie)
    assert wynik_lista == expected_lista
    assert wynik_liczba == expected_liczba


def test_wzorzec_6():
    wejscie = ",a,b,"  # leading and trailing commas
    expected_lista = ["a", "b"]
    expected_liczba = 2
    wynik_lista, wynik_liczba = przetworz_wejscie(wejscie)
    assert wynik_lista == expected_lista
    assert wynik_liczba == expected_liczba


def test_wzorzec_7():
    wejscie = "A, a, A "  # case-insensitive normalization only (no dedupe)
    expected_lista = ["a", "a", "a"]
    expected_liczba = 3
    wynik_lista, wynik_liczba = przetworz_wejscie(wejscie)
    assert wynik_lista == expected_lista
    assert wynik_liczba == expected_liczba


def test_wzorzec_8():
    wejscie = "hello,world!"  # punctuation is preserved
    expected_lista = ["hello", "world!"]
    expected_liczba = 2
    wynik_lista, wynik_liczba = przetworz_wejscie(wejscie)
    assert wynik_lista == expected_lista
    assert wynik_liczba == expected_liczba


def test_wzorzec_9():
    wejscie = "Zażółć, gĘślĄ "  # unicode / polish characters and casing
    expected_lista = ["zażółć", "gęślą"]
    expected_liczba = 2
    wynik_lista, wynik_liczba = przetworz_wejscie(wejscie)
    assert wynik_lista == expected_lista
    assert wynik_liczba == expected_liczba


def test_wzorzec_10():
    wejscie = ",".join(["x"] * 100)  # many items
    expected_lista = ["x"] * 100
    expected_liczba = 100
    wynik_lista, wynik_liczba = przetworz_wejscie(wejscie)
    assert wynik_lista == expected_lista
    assert wynik_liczba == expected_liczba
