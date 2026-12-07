import tkinter as tk
from tkinter import ttk
from classes import (
    SinglyLinkedList,
    DoublyLinkedList,
    CircularSinglyLinkedList,
    CircularDoublyLinkedList,
    QueueFIFO,
    StackLIFO,
)


class DataStructuresApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Wizualizacja Struktur Danych")
        self.root.geometry("950x600")

        self.structures = {
            "Lista jednokierunkowa": SinglyLinkedList,
            "Lista dwukierunkowa": DoublyLinkedList,
            "Lista cykliczna jednokierunkowa": CircularSinglyLinkedList,
            "Lista cykliczna dwukierunkowa": CircularDoublyLinkedList,
            "Kolejka FIFO": QueueFIFO,
            "Stos LIFO": StackLIFO,
        }

        self.current_name = "Lista jednokierunkowa"
        self.structure = self.structures[self.current_name]()
        self.highlighted_index = None
        self.last_operation = "Utworzono pustą strukturę."

        self._build_ui()
        self._update_buttons()
        self._refresh_view()

    def _build_ui(self):
        # Górny panel sterowania
        top_frame = ttk.Frame(self.root, padding=10)
        top_frame.pack(fill=tk.X)

        ttk.Label(top_frame, text="Struktura:").pack(side=tk.LEFT, padx=(0, 5))
        self.combo = ttk.Combobox(
            top_frame,
            values=list(self.structures.keys()),
            state="readonly",
            width=30,
        )
        self.combo.set(self.current_name)
        self.combo.pack(side=tk.LEFT, padx=(0, 15))
        self.combo.bind("<<ComboboxSelected>>", self._on_structure_change)

        ttk.Label(top_frame, text="Wartość (liczba całkowita):").pack(
            side=tk.LEFT, padx=(0, 5)
        )
        self.entry_val = ttk.Entry(top_frame, width=12)
        self.entry_val.pack(side=tk.LEFT, padx=(0, 10))

        ttk.Button(
            top_frame, text="Wyczyść strukturę", command=self._clear_structure
        ).pack(side=tk.RIGHT)

        # Panel przycisków operacji
        self.buttons_frame = ttk.Frame(self.root, padding=(10, 5))
        self.buttons_frame.pack(fill=tk.X)

        # Komunikat błędu / statusu walidacji
        self.error_var = tk.StringVar(value="")
        self.error_label = tk.Label(
            self.root, textvariable=self.error_var, fg="red", font=("Arial", 10, "bold")
        )
        self.error_label.pack(fill=tk.X, padx=10)

        # Obszar rysowania (Canvas + Scrollbar)
        canvas_frame = ttk.Frame(self.root, padding=10)
        canvas_frame.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(
            canvas_frame, bg="white", relief=tk.SUNKEN, borderwidth=1
        )
        h_scroll = ttk.Scrollbar(
            canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview
        )
        self.canvas.configure(xscrollcommand=h_scroll.set)

        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Dolny panel informacyjny
        info_frame = ttk.LabelFrame(
            self.root, text="Informacje o strukturze", padding=10
        )
        info_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        self.info_head = ttk.Label(info_frame, text="Początek: Brak")
        self.info_head.grid(row=0, column=0, sticky=tk.W, padx=(0, 30))

        self.info_tail = ttk.Label(info_frame, text="Koniec: Brak")
        self.info_tail.grid(row=0, column=1, sticky=tk.W, padx=(0, 30))

        self.info_size = ttk.Label(info_frame, text="Liczba elementów: 0")
        self.info_size.grid(row=0, column=2, sticky=tk.W)

        self.info_result = ttk.Label(
            info_frame,
            text="Wynik ostatniej operacji: -",
            font=("Arial", 10, "bold"),
        )
        self.info_result.grid(row=1, column=0, columnspan=3, sticky=tk.W, pady=(8, 0))

    def _on_structure_change(self, event=None):
        self.current_name = self.combo.get()
        self.structure = self.structures[self.current_name]()
        self.highlighted_index = None
        self.error_var.set("")
        self.last_operation = f"Zmieniono strukturę na: {self.current_name}."
        self._update_buttons()
        self._refresh_view()

    def _clear_structure(self):
        self.structure = self.structures[self.current_name]()
        self.highlighted_index = None
        self.error_var.set("")
        self.last_operation = "Wyczyszczono strukturę."
        self._refresh_view()

    def _update_buttons(self):
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()

        if self.current_name == "Kolejka FIFO":
            actions = [
                ("Enqueue (dodaj)", self._op_enqueue),
                ("Dequeue (usuń)", self._op_dequeue),
                ("Peek (podejrzyj)", self._op_peek),
            ]
        elif self.current_name == "Stos LIFO":
            actions = [
                ("Push (dodaj)", self._op_push),
                ("Pop (zdejmij)", self._op_pop),
            ]
        else:
            actions = [
                ("Dodaj na początek", self._op_add_beg),
                ("Dodaj na koniec", self._op_add_end),
                ("Usuń z początku", self._op_rem_beg),
                ("Usuń z końca", self._op_rem_end),
                ("Usuń wartość", self._op_rem_val),
                ("Wyszukaj", self._op_find),
            ]

        for label, cmd in actions:
            ttk.Button(self.buttons_frame, text=label, command=cmd).pack(
                side=tk.LEFT, padx=4, pady=4
            )

    def _get_int_input(self):
        raw = self.entry_val.get().strip()
        if not raw:
            self.error_var.set(
                "Błąd: Pole wartości jest puste. Wpisz liczbę całkowitą."
            )
            return None
        try:
            val = int(raw)
            self.error_var.set("")
            return val
        except ValueError:
            self.error_var.set(f"Błąd: '{raw}' nie jest poprawną liczbą całkowitą!")
            return None

    # --- Operacje dla list ---
    def _op_add_beg(self):
        val = self._get_int_input()
        if val is None:
            return
        self.structure.add_at_beginning(val)
        self.highlighted_index = 0
        self.last_operation = f"Dodano {val} na początek."
        self._refresh_view()

    def _op_add_end(self):
        val = self._get_int_input()
        if val is None:
            return
        self.structure.add_at_end(val)
        self.highlighted_index = len(self._get_elements()) - 1
        self.last_operation = f"Dodano {val} na koniec."
        self._refresh_view()

    def _op_rem_beg(self):
        self.error_var.set("")
        self.highlighted_index = None
        removed = self.structure.remove_from_beginning()
        if removed is None:
            self.last_operation = "Nie usunięto — struktura jest pusta."
        else:
            self.last_operation = f"Usunięto z początku wartość: {removed}."
        self._refresh_view()

    def _op_rem_end(self):
        self.error_var.set("")
        self.highlighted_index = None
        removed = self.structure.remove_from_end()
        if removed is None:
            self.last_operation = "Nie usunięto — struktura jest pusta."
        else:
            self.last_operation = f"Usunięto z końca wartość: {removed}."
        self._refresh_view()

    def _op_rem_val(self):
        val = self._get_int_input()
        if val is None:
            return
        self.highlighted_index = None
        removed = self.structure.remove_value(val)
        if removed is None:
            self.last_operation = f"Nie znaleziono wartości {val} do usunięcia."
        else:
            self.last_operation = f"Usunięto wartość: {removed}."
        self._refresh_view()

    def _op_find(self):
        val = self._get_int_input()
        if val is None:
            return
        elements = self._get_elements()
        node = self.structure.find(val)
        if node is not None and val in elements:
            self.highlighted_index = elements.index(val)
            self.last_operation = (
                f"Znaleziono wartość {val} na pozycji {self.highlighted_index}."
            )
        else:
            self.highlighted_index = None
            self.last_operation = f"Wartość {val} nie występuje w strukturze."
        self._refresh_view()

    # --- Operacje dla kolejki FIFO ---
    def _op_enqueue(self):
        val = self._get_int_input()
        if val is None:
            return
        self.structure.enqueue(val)
        self.highlighted_index = len(self._get_elements()) - 1
        self.last_operation = f"Enqueue: dodano {val} na koniec kolejki."
        self._refresh_view()

    def _op_dequeue(self):
        self.error_var.set("")
        self.highlighted_index = None
        removed = self.structure.dequeue()
        if removed is None:
            self.last_operation = "Dequeue: kolejka jest pusta."
        else:
            self.last_operation = f"Dequeue: zdjęto z początku wartość {removed}."
        self._refresh_view()

    def _op_peek(self):
        self.error_var.set("")
        val = self.structure.peek()
        if val is None:
            self.highlighted_index = None
            self.last_operation = "Peek: kolejka jest pusta."
        else:
            self.highlighted_index = 0
            self.last_operation = f"Peek: pierwszy element to {val}."
        self._refresh_view()

    # --- Operacje dla stosu LIFO ---
    def _op_push(self):
        val = self._get_int_input()
        if val is None:
            return
        self.structure.push(val)
        self.highlighted_index = 0
        self.last_operation = f"Push: dodano {val} na szczyt stosu."
        self._refresh_view()

    def _op_pop(self):
        self.error_var.set("")
        self.highlighted_index = None
        removed = self.structure.pop()
        if removed is None:
            self.last_operation = "Pop: stos jest pusty."
        else:
            self.last_operation = f"Pop: zdjęto ze szczytu wartość {removed}."
        self._refresh_view()

    # --- Pomocnicze pobieranie danych ---
    def _get_elements(self):
        if isinstance(self.structure, QueueFIFO):
            res = self.structure.to_list()
            return res if res is not None else self.structure.queue.to_list()
        return self.structure.to_list()

    def _get_head_tail(self):
        if isinstance(self.structure, QueueFIFO):
            inner = self.structure.queue
        elif isinstance(self.structure, StackLIFO):
            inner = self.structure.stack
        else:
            inner = self.structure

        head_val = inner.head.value if inner.head else "Brak"
        tail_val = inner.tail.value if inner.tail else "Brak"
        return head_val, tail_val

    # --- Rysowanie i odświeżanie widoku ---
    def _refresh_view(self):
        elements = self._get_elements()
        head_val, tail_val = self._get_head_tail()

        if self.current_name == "Kolejka FIFO":
            self.info_head.config(text=f"Początek (Front): {head_val}")
            self.info_tail.config(text=f"Koniec (Rear): {tail_val}")
        elif self.current_name == "Stos LIFO":
            self.info_head.config(text=f"Szczyt (Top): {head_val}")
            self.info_tail.config(text=f"Dno (Bottom): {tail_val}")
        else:
            self.info_head.config(text=f"Początek (Head): {head_val}")
            self.info_tail.config(text=f"Koniec (Tail): {tail_val}")

        self.info_size.config(text=f"Liczba elementów: {len(elements)}")
        self.info_result.config(text=f"Wynik ostatniej operacji: {self.last_operation}")

        self._draw_canvas(elements)

    def _draw_canvas(self, elements):
        self.canvas.delete("all")
        if not elements:
            self.canvas.create_text(
                450, 150, text="Struktura jest pusta", font=("Arial", 14), fill="gray"
            )
            self.canvas.configure(scrollregion=(0, 0, 900, 300))
            return

        is_doubly = "dwukierunkowa" in self.current_name
        is_circular = "cykliczna" in self.current_name

        box_w = 70
        box_h = 44
        gap = 50
        start_x = 60
        y_top = 130
        y_bot = y_top + box_h

        coords = []
        for i, val in enumerate(elements):
            x1 = start_x + i * (box_w + gap)
            x2 = x1 + box_w
            coords.append((x1, y_top, x2, y_bot))

            fill_color = "#FFE082" if i == self.highlighted_index else "#E3F2FD"
            outline_color = "#FF8F00" if i == self.highlighted_index else "#1565C0"

            # Prostokąt węzła
            self.canvas.create_rectangle(
                x1, y_top, x2, y_bot, fill=fill_color, outline=outline_color, width=2
            )
            # Wartość w środku
            self.canvas.create_text(
                (x1 + x2) / 2,
                (y_top + y_bot) / 2,
                text=str(val),
                font=("Arial", 12, "bold"),
            )

            # Etykiety Head / Tail
            if i == 0:
                lbl = "TOP" if self.current_name == "Stos LIFO" else "HEAD"
                self.canvas.create_text(
                    (x1 + x2) / 2,
                    y_top - 16,
                    text=lbl,
                    fill="#2E7D32",
                    font=("Arial", 9, "bold"),
                )
            if i == len(elements) - 1:
                lbl = "BOTTOM" if self.current_name == "Stos LIFO" else "TAIL"
                offset = -30 if len(elements) == 1 else -16
                self.canvas.create_text(
                    (x1 + x2) / 2,
                    y_top + offset,
                    text=lbl,
                    fill="#C62828",
                    font=("Arial", 9, "bold"),
                )

        # Strzałki pomiędzy sąsiednimi węzłami
        for i in range(len(coords) - 1):
            x1_a, _, x2_a, _ = coords[i]
            x1_b, _, _, _ = coords[i + 1]

            if is_doubly:
                # Strzałka w prawo (next)
                self.canvas.create_line(
                    x2_a,
                    y_top + 14,
                    x1_b,
                    y_top + 14,
                    arrow=tk.LAST,
                    width=2,
                    fill="#1565C0",
                )
                # Strzałka w lewo (previous)
                self.canvas.create_line(
                    x1_b,
                    y_bot - 14,
                    x2_a,
                    y_bot - 14,
                    arrow=tk.LAST,
                    width=2,
                    fill="#6A1B9A",
                )
            else:
                mid_y = (y_top + y_bot) / 2
                self.canvas.create_line(
                    x2_a, mid_y, x1_b, mid_y, arrow=tk.LAST, width=2, fill="#1565C0"
                )

        # Strzałki powrotne dla struktur cyklicznych
        if is_circular:
            first_x1, _, first_x2, _ = coords[0]
            last_x1, _, last_x2, _ = coords[-1]
            mid_first = (first_x1 + first_x2) / 2
            mid_last = (last_x1 + last_x2) / 2

            if len(coords) == 1:
                # Pętla dla pojedynczego elementu
                self.canvas.create_line(
                    last_x2,
                    y_top + 15,
                    last_x2 + 25,
                    y_top + 15,
                    last_x2 + 25,
                    y_bot + 25,
                    mid_first,
                    y_bot + 25,
                    mid_first,
                    y_bot,
                    arrow=tk.LAST,
                    width=2,
                    fill="#D84315",
                )
            else:
                # Powrót tail -> head dołem
                return_y = y_bot + 35
                self.canvas.create_line(
                    mid_last,
                    y_bot,
                    mid_last,
                    return_y,
                    mid_first,
                    return_y,
                    mid_first,
                    y_bot,
                    arrow=tk.LAST,
                    width=2,
                    fill="#D84315",
                )
                self.canvas.create_text(
                    (mid_first + mid_last) / 2,
                    return_y + 12,
                    text="cykl (tail -> head)",
                    fill="#D84315",
                    font=("Arial", 9),
                )

                if is_doubly:
                    # Powrót head -> tail górą
                    top_return_y = y_top - 45
                    self.canvas.create_line(
                        mid_first,
                        y_top - 25,
                        mid_first,
                        top_return_y,
                        mid_last,
                        top_return_y,
                        mid_last,
                        y_top - 25,
                        arrow=tk.LAST,
                        width=2,
                        fill="#6A1B9A",
                    )
                    self.canvas.create_text(
                        (mid_first + mid_last) / 2,
                        top_return_y - 10,
                        text="cykl (head -> tail)",
                        fill="#6A1B9A",
                        font=("Arial", 9),
                    )

        total_width = max(900, coords[-1][2] + 80)
        self.canvas.configure(scrollregion=(0, 0, total_width, 320))


if __name__ == "__main__":
    root = tk.Tk()
    app = DataStructuresApp(root)
    root.mainloop()
