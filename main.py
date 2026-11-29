# Dawid Sobota 78618
# Biblioteka

import json
from abc import ABC, abstractmethod
from pathlib import Path


class Ksiazka(ABC):
    def __init__(self, id, tytul, autor, czytelnik_id=None):
        self.id = id
        self.tytul = tytul
        self.autor = autor
        self.__czytelnik_id = czytelnik_id

    @property
    def czytelnik_id(self):
        return self.__czytelnik_id

    def wypozycz(self, czytelnik_id):
        if self.__czytelnik_id is not None:
            raise ValueError("Książka jest już wypożyczona.")
        self.__czytelnik_id = czytelnik_id

    def zwroc(self, czytelnik_id):
        if self.__czytelnik_id is None:
            raise ValueError("Ta książka nie jest wypożyczona.")
        if self.__czytelnik_id != czytelnik_id:
            raise ValueError("Tę książkę wypożyczył inny czytelnik.")
        self.__czytelnik_id = None

    @abstractmethod
    def okres_wypozyczenia(self):
        pass


class Powiesc(Ksiazka):
    typ = "powiesc"

    def okres_wypozyczenia(self):
        return 30


class Podrecznik(Ksiazka):
    typ = "podrecznik"

    def okres_wypozyczenia(self):
        return 14


class Czytelnik:
    def __init__(self, id, imie):
        self.id = id
        self.imie = imie

    def wypozycz(self, ksiazka):
        ksiazka.wypozycz(self.id)

    def zwroc(self, ksiazka):
        ksiazka.zwroc(self.id)


class Biblioteka:
    ROZMIAR_STRONY = 20

    def __init__(self, plik):
        self.plik = plik
        self.ksiazki = {}
        typy = {Powiesc.typ: Powiesc, Podrecznik.typ: Podrecznik}
        dane = json.loads(plik.read_text(encoding="utf-8-sig"))

        for wpis in dane:
            typ_ksiazki = typy[wpis["typ"]]
            ksiazka = typ_ksiazki(
                wpis["id"], wpis["tytul"], wpis["autor"], wpis["czytelnik_id"]
            )
            self.ksiazki[ksiazka.id] = ksiazka

    def liczba_stron(self):
        return (len(self.ksiazki) + self.ROZMIAR_STRONY - 1) // self.ROZMIAR_STRONY

    def strona(self, numer):
        if not 1 <= numer <= self.liczba_stron():
            raise ValueError("Nie ma takiej strony.")
        poczatek = (numer - 1) * self.ROZMIAR_STRONY
        return list(self.ksiazki.values())[poczatek:poczatek + self.ROZMIAR_STRONY]

    def znajdz(self, id):
        ksiazka = self.ksiazki.get(id)
        if ksiazka is None:
            raise ValueError("Nie ma książki o tym ID.")
        return ksiazka

    def wypozyczone(self, czytelnik_id):
        return [
            ksiazka for ksiazka in self.ksiazki.values()
            if ksiazka.czytelnik_id == czytelnik_id
        ]

    def zapisz(self):
        dane = []
        for ksiazka in self.ksiazki.values():
            dane.append({
                "id": ksiazka.id,
                "tytul": ksiazka.tytul,
                "autor": ksiazka.autor,
                "typ": ksiazka.typ,
                "czytelnik_id": ksiazka.czytelnik_id,
            })

        plik_tymczasowy = self.plik.with_suffix(".tmp")
        plik_tymczasowy.write_text(
            json.dumps(dane, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        plik_tymczasowy.replace(self.plik)


def pobierz_liczbe(pytanie):
    try:
        return int(input(pytanie))
    except ValueError:
        raise ValueError("Podaj liczbę całkowitą.") from None


def main():
    plik = Path(__file__).with_name("ksiazki.json")
    biblioteka = Biblioteka(plik)
    czytelnik = Czytelnik(78618, "Dawid Sobota")
    print(f"Czytelnik: {czytelnik.imie} (ID {czytelnik.id})")

    while True:
        print("\n1. Pokaż książki\n2. Wypożycz książkę\n3. Zwróć książkę"
              "\n4. Pokaż wypożyczone\n0. Zakończ")
        wybor = input("Wybierz opcję: ").strip()

        try:
            if wybor == "0":
                return
            if wybor == "1":
                numer = pobierz_liczbe(f"Numer strony (1–{biblioteka.liczba_stron()}): ")
                for ksiazka in biblioteka.strona(numer):
                    stan = "dostępna" if ksiazka.czytelnik_id is None else "wypożyczona"
                    print(f"{ksiazka.id}. {ksiazka.tytul} | {ksiazka.autor} | "
                          f"{stan} | {ksiazka.okres_wypozyczenia()} dni")
            elif wybor == "2":
                ksiazka = biblioteka.znajdz(pobierz_liczbe("ID książki: "))
                czytelnik.wypozycz(ksiazka)
                biblioteka.zapisz()
                print(f"Wypożyczono na {ksiazka.okres_wypozyczenia()} dni.")
            elif wybor == "3":
                ksiazka = biblioteka.znajdz(pobierz_liczbe("ID książki: "))
                czytelnik.zwroc(ksiazka)
                biblioteka.zapisz()
                print("Zwrócono książkę.")
            elif wybor == "4":
                wypozyczone = biblioteka.wypozyczone(czytelnik.id)
                if not wypozyczone:
                    print("Nie masz wypożyczonych książek.")
                for ksiazka in wypozyczone:
                    print(f"{ksiazka.id}. {ksiazka.tytul} | {ksiazka.autor}")
            else:
                print("Nie ma takiej opcji.")
        except ValueError as blad:
            print(blad)


if __name__ == "__main__":
    try:
        main()
    except OSError as blad:
        print(f"Błąd odczytu lub zapisu katalogu: {blad}")
    except json.JSONDecodeError:
        print("Plik ksiazki.json nie zawiera poprawnego JSON-a.")
    except (EOFError, KeyboardInterrupt):
        print("\nZakończono program.")
