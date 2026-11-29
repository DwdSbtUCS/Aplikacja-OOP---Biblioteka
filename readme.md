# Dawid Sobota 78618
# Biblioteka

Konsolowa biblioteka w Pythonie z katalogiem 3 000 fikcyjnych książek. Użytkownik (Dawid) może przeglądać katalog, wypożyczać i zwracać książki oraz sprawdzać swoje wypożyczenia. Stan wypożyczeń jest zapisywany w `ksiazki.json`.

Dane przykładowe wygenerowano za pomocą JSON Generatora. Adres www: [https://json-generator.com/]

## Uruchomienie

Otwórz terminal w folderze z `main.py` i `ksiazki.json` i uruchom program za pomocą python main.py

Dostępne opcje:

`1` Pokaż książki 
`2` Wypożycz książkę 
`3` Zwróć książkę 
`4` Pokaż wypożyczone 
`0` Zakończ

## Klasy i ich odpowiedzialność

| Klasa | Odpowiedzialność | Właściwości | Najważniejsze metody |
| --- | --- | --- | --- |
| `Ksiazka` | Przechowuje dane wspólne dla książek. | `id`, `tytul`, `autor`, `czytelnik_id` do odczytu | `wypozycz()`, `zwroc()`, abstrakcyjna `okres_wypozyczenia()` |
| `Powiesc` | Określa okres wypożyczenia powieści. | `typ` i właściwości odziedziczone po `Ksiazka` | `okres_wypozyczenia()` |
| `Podrecznik` | Określa okres wypożyczenia podręcznika. | `typ` i właściwości odziedziczone po `Ksiazka` | `okres_wypozyczenia()` |
| `Czytelnik` | Wykonuje operacje na książce ze swoim ID. | `id`, `imie` | `wypozycz(ksiazka)`, `zwroc(ksiazka)` |
| `Biblioteka` | Wczytuje katalog, udostępnia książki i zapisuje zmiany. | `plik`, `ksiazki` | `liczba_stron()`, `strona()`, `znajdz()`, `wypozyczone()`, `zapisz()` |

Konstruktor `Ksiazka` przyjmuje ID, tytuł i autora, a opcjonalne ID czytelnika pozwala odtworzyć zapisany stan wypożyczenia. `Biblioteka` tworzy obiekty `Powiesc` lub `Podrecznik` na podstawie pola `typ` w katalogu. Menu tworzy obiekt `Czytelnik` z ID i imieniem.
Książki mają unikalne ID od 1 do 3000, a przykładowy czytelnik ma ID 78618.

## Relacje między klasami

- **Dziedziczenie.** `Powiesc` i `Podrecznik` są rodzajami `Ksiazka` i korzystają z jej wspólnych danych oraz reguł wypożyczenia.
- **Kolekcja obiektów.** `Biblioteka` przechowuje książki w słowniku, w którym kluczem jest ID książki. `znajdz()` zwraca obiekt książki do użycia w menu.
- **Parametr metody.** `Czytelnik.wypozycz()` i `Czytelnik.zwroc()` przyjmują obiekt książki i wywołują odpowiednią operację na nim.
- **Powiązanie przez ID.** Wypożyczona książka przechowuje ID czytelnika. Przy zwrocie klasa `Ksiazka` sprawdza, czy ID się zgadza. Wartość `null` w JSON oznacza, że książka jest dostępna.

## Cztery zasady OOP

- **Enkapsulacja.** `Ksiazka` przechowuje ID czytelnika w prywatnym polu `__czytelnik_id`. Właściwość `czytelnik_id` pozwala je odczytać. Metody `wypozycz()` i `zwroc()` sprawdzają, czy zmiana stanu jest dozwolona.
- **Dziedziczenie.** `Powiesc` i `Podrecznik` dziedziczą konstruktor oraz metody wypożyczania i zwracania z klasy `Ksiazka`.
- **Polimorfizm.** Menu dla każdej książki wywołuje `okres_wypozyczenia()`. Wynik zależy od klasy obiektu i wynosi 30 albo 14 dni.
- **Abstrakcja.** `Ksiazka` dziedziczy po `ABC`, a `@abstractmethod` wymaga, aby każda konkretna podklasa zdefiniowała `okres_wypozyczenia()`.
