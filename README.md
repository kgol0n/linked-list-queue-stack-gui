# 📊 Implementacja i wizualizacja struktur danych w Pythonie (Tkinter)

Projekt z przedmiotu **Algorytmy i struktury danych** (Ćwiczenie 9 i 10). Zawiera napisaną od podstaw implementację struktur danych (czterech rodzajów list wiązanych, kolejki FIFO oraz stosu LIFO) w języku Python, zestaw testów konsolowych weryfikujących ich działanie oraz graficzny interfejs użytkownika (GUI) w bibliotece `tkinter` umożliwiający ich interaktywną wizualizację.

---

## 🧩 Zaimplementowane struktury danych i hierarchia klas

Wszystkie struktury zostały zaimplementowane obiektowo w pliku `classes.py` w oparciu o wspólną klasę węzła `Node` (przechowującą `value`, `next_node` oraz `previous_node`), bez użycia wbudowanej listy Pythona (`list`) jako magazynu danych:

1. ➡️ **Lista jednokierunkowa (`SinglyLinkedList`)** – klasa bazowa przechowująca wskaźniki `head`, `tail` oraz licznik elementów `size`. Ostatni węzeł wskazuje na `None`.
2. ↔️ **Lista dwukierunkowa (`DoublyLinkedList`)** – dziedziczy po `SinglyLinkedList`, rozszerzając węzły o połączenia wsteczne (`previous_node`) oraz dodając metodę odczytu od końca (`to_list_reverse()`).
3. 🔄 **Lista cykliczna jednokierunkowa (`CircularSinglyLinkedList`)** – dziedziczy po `SinglyLinkedList`, utrzymując połączenie końca z początkiem (`tail.next_node = head`).
4. 🔁 **Lista cykliczna dwukierunkowa (`CircularDoublyLinkedList`)** – dziedziczy po `DoublyLinkedList`, łącząc dwukierunkowość z cyklicznością (`tail.next_node = head` oraz `head.previous_node = tail`).
5. 🚶‍♂️ **Kolejka FIFO (`QueueFIFO`)** – osobna klasa korzystająca z kompozycji (wewnętrzny obiekt `SinglyLinkedList`). Udostępnia operacje `enqueue(value)` (dodanie na koniec), `dequeue()` (pobranie z początku) oraz `peek()` (podgląd pierwszego elementu).
6. 📚 **Stos LIFO (`StackLIFO`)** – osobna klasa korzystająca z kompozycji (wewnętrzny obiekt `SinglyLinkedList`). Udostępnia operacje `push(value)` (dodanie na szczyt/początek) oraz `pop()` (zdjęcie ze szczytu/początku).

---

## 🧬 Wykorzystanie dziedziczenia (metody przejęte vs zmodyfikowane)

Zgodnie z założeniami projektu uniknięto duplikowania kodu poprzez wykorzystanie dziedziczenia po klasie bazowej `SinglyLinkedList`:

### 1. `DoublyLinkedList(SinglyLinkedList)`
* **Wykorzystane bez zmian (dziedziczone):** `remove_from_end()`, `find()`, `to_list()`, `count_elements()`.
* **Zmodyfikowane / nadpisane:**
  * `add_at_beginning()`, `add_at_end()`, `remove_from_beginning()`, `remove_value()` – wywołują logikę klasy bazowej lub aktualizują dodatkowo wskaźnik `previous_node` sąsiednich węzłów.
* **Dodane:** `to_list_reverse()` (przejście od `tail` do `head` po wskaźnikach `previous_node`).

### 2. `CircularSinglyLinkedList(SinglyLinkedList)`
* **Wykorzystane bez zmian (dziedziczone):** `count_elements()`.
* **Zmodyfikowane / nadpisane:**
  * `add_at_beginning()`, `add_at_end()` – po wywołaniu metody z `SinglyLinkedList` ustawiają połączenie cykliczne `self.tail.next_node = self.head`.
  * `remove_from_beginning()`, `remove_from_end()`, `remove_value()`, `find()`, `to_list()` – tymczasowo rozrywają cykl (`self.tail.next_node = None`), delegują wykonanie operacji do bezpiecznej metody z klasy bazowej (co zapobiega nieskończonym pętlom), a następnie przywracają cykl dla niepustej listy.

### 3. `CircularDoublyLinkedList(DoublyLinkedList)`
* **Wykorzystane bez zmian (dziedziczone):** `count_elements()` (z `SinglyLinkedList` przez `DoublyLinkedList`).
* **Zmodyfikowane / nadpisane:**
  * `add_at_beginning()`, `add_at_end()` – po wykonaniu operacji z `DoublyLinkedList` domykają cykl w obie strony (`tail.next_node = head` oraz `head.previous_node = tail`).
  * `remove_from_beginning()`, `remove_from_end()`, `remove_value()`, `find()`, `to_list()`, `to_list_reverse()` – tymczasowo rozcinają oba połączenia cykliczne na końcach, wywołują odpowiednią metodę z `DoublyLinkedList`, a następnie odbudowują cykl w obu kierunkach.

---

## 📁 Struktura projektu

* `classes.py` – definicja klasy `Node` oraz implementacja wszystkich 6 struktur danych.
* `main.py` – aplikacja okienkowa stworzona w bibliotece `tkinter`, umożliwiająca wybór struktury z listy rozwijanej, wprowadzanie liczb całkowitych, wykonywanie odpowiednich operacji, wizualizację węzłów i strzałek (w tym pętli powrotnych w listach cyklicznych) oraz podgląd statusu i komunikatów błędów.
* `tests.py` – zestaw automatycznych testów jednostkowych weryfikujących poprawność działania wszystkich struktur.

---

## 🚀 Wymagania i instrukcja uruchomienia

Projekt korzysta wyłącznie ze standardowej biblioteki języka Python oraz modułu `tkinter` (nie wymaga instalowania zewnętrznych zależności przez `pip`).

### ⚙️ Wymagania
* **Python 3.x** (projekt rozwijany i testowany na wersji Python 3.15.2).
* **Biblioteka `tkinter`**:
  * W systemach **Windows** i **macOS** jest instalowana domyślnie razem z Pythonem.
  * W systemach **Linux** może wymagać doinstalowania z menedżera pakietów (np. w Fedorze: `sudo dnf install python3-tkinter`, w Ubuntu/Debianie: `sudo apt install python3-tk`).

### ▶️ Uruchomienie aplikacji okienkowej (GUI)
W katalogu głównym repozytorium wykonaj polecenie:
```bash
python main.py
```
*(w zależności od konfiguracji systemu może być wymagane użycie `python3 main.py`)*

### 🧪 Uruchomienie testów konsolowych
Aby zweryfikować poprawność wszystkich metod i przypadków brzegowych w konsoli, wykonaj:
```bash
python tests.py
```

---

## ✅ Opis przypadków testowych

Poprawność działania projektu została zweryfikowana zarówno automatycznymi asercjami w pliku `tests.py`, jak i manualnie w interfejsie graficznym (`main.py`). Poniżej opisano kluczowe przetestowane scenariusze:

1. **Test pustej struktury (wszystkie struktury):**
   * **Działanie:** Próba usunięcia elementu (`remove_from_beginning()`, `remove_from_end()`, `remove_value()`, `dequeue()`, `pop()`), podglądu (`peek()`) oraz wyszukania (`find()`) na pustej strukturze.
   * **Oczekiwany rezultat:** Wszystkie metody zwracają `None`, licznik elementów wynosi `0`, a program nie zgłasza wyjątków i działa dalej.
2. **Test pojedynczego węzła i duplikatów (wszystkie listy):**
   * **Działanie:** Dodanie pojedynczego elementu (np. `3`) i jego usunięcie – sprawdzenie wyzerowania wskaźników `head` i `tail`. Następnie dodanie elementów z duplikatami `[4, 9, 4, 2]`, wyszukanie (`find(4)`) i usunięcie (`remove_value(4)`).
   * **Oczekiwany rezultat:** Po usunięciu jedynego węzła `head` i `tail` mają wartość `None`. Przy duplikatach operacje `find(4)` oraz `remove_value(4)` operują wyłącznie na pierwszym wystąpieniu od początku listy (wynik po usunięciu: `[9, 4, 2]`).
3. **Test list dwukierunkowych i cyklicznych (przejście wstecz oraz brak nieskończonych pętli):**
   * **Działanie:** Dodanie elementów `4, 9, 2` do `DoublyLinkedList`, `CircularSinglyLinkedList` oraz `CircularDoublyLinkedList`. Wyszukanie nieistniejącej wartości `99` (`find(99)`), odczyt listy `to_list()` oraz odczyt od końca `to_list_reverse()`.
   * **Oczekiwany rezultat:** Operacje na listach cyklicznych kończą się po jednym pełnym obiegu (brak zawieszenia programu), `find(99)` zwraca `None`, `to_list()` zwraca `[4, 9, 2]`, a `to_list_reverse()` zwraca `[2, 9, 4]`.
4. **Test kolejki FIFO i stosu LIFO:**
   * **Działanie:** Dodanie kolejno wartości `4, 9, 2` do `QueueFIFO` (`enqueue`) oraz `StackLIFO` (`push`), a następnie czterokrotne pobranie elementu (`dequeue` / `pop`).
   * **Oczekiwany rezultat:** Kolejka zwraca wartości w kolejności `4, 9, 2, None` (FIFO), natomiast stos w kolejności `2, 9, 4, None` (LIFO).
5. **Test walidacji danych wejściowych w GUI (`main.py`):**
   * **Działanie:** Wpisanie w pole tekstowe ciągu znaków niebędącego liczbą całkowitą (np. `"abc"` lub pustego pola) i kliknięcie przycisku dodawania lub wyszukiwania.
   * **Oczekiwany rezultat:** Wyświetlany jest czytelny komunikat błędu na czerwono, a stan aktualnie wybranej struktury danych oraz rysunek na płótnie (`Canvas`) nie ulegają zmianie.

---

## 🤖 Wykorzystanie narzędzi AI

Zgodnie z wymaganiami projektu, cała logika struktur danych oraz testy zostały zaimplementowane samodzielnie, natomiast narzędzia sztucznej inteligencji wykorzystano wyłącznie jako wsparcie przy warstwie prezentacji i dokumentacji:

* **Samodzielna implementacja (`classes.py`, `tests.py`):** Wszystkie klasy węzłów, list, kolejki i stosu oraz testy jednostkowe zostały zaprojektowane (z wykorzystaniem wcześniejszego rozrysowania wskaźników na kartce) i napisane w 100% samodzielnie przez autora projektu, bez użycia narzędzi AI.
* **Wykorzystanie AI (`main.py`):** Interfejs graficzny w bibliotece `tkinter` (układ widgetów, obsługa zdarzeń przycisków, dynamiczne rysowanie prostokątów węzłów i strzałek na obiekcie `Canvas`) został wygenerowany przy pomocy narzędzi AI na podstawie gotowego pliku `classes.py`. Wszystkie przyciski GUI wywołują bezpośrednio metody zaimplementowanych klas z pliku `classes.py`.
* **Wykorzystanie AI (`README.md`):** Struktura i treść dokumentacji zostały wygenerowane z pomocą AI na podstawie kodu źródłowego oraz wymagań projektowych, a następnie dostosowane przez autora.