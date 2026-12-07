class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0  # może być z podłogą, może być bez

    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head  # nastepny nowego to stary pierwszy element
            self.head = (
                new_node  # nowy pierwszy element listy to nowo stworzony element
            )
        self.size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:  # dla pustej listy
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node  # nastepny element ogona to nowy wezel
            self.tail = new_node  # koniec listy to nowy wezel
        self.size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None  # nie rób nic
        removed_value = self.head.value
        self.head = self.head.next_node
        self.size -= 1

        if self.head is None:
            self.tail = None
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None

        # lista jednoelementowa
        if self.head == self.tail:
            removed_value = self.head.value
            self.head = None
            self.tail = None
            self.size -= 1
            return removed_value

        # dwa lub więcej elementów
        current = self.head
        next_node = current.next_node

        while next_node.next_node is not None:
            current = next_node
            next_node = current.next_node

        removed_value = next_node.value
        next_node = None
        current.next_node = None
        self.tail = current
        self.size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None
        elif self.head.value == value:
            removed_value = self.head.value
            if self.head.next_node is None:
                self.head = None
                self.tail = None
            else:
                self.head = self.head.next_node

            self.size -= 1
            return removed_value
        else:
            current = self.head
            next_node = current.next_node

            while next_node is not None:
                if next_node.value == value:
                    removed_value = next_node.value
                    current.next_node = next_node.next_node
                    self.size -= 1
                    if next_node.next_node is None:
                        self.tail = current
                    return removed_value
                else:
                    current = next_node
                    next_node = current.next_node

    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next_node
        return None

    def to_list(self):
        nums = []
        current = self.head

        while current is not None:
            nums.append(current.value)
            current = current.next_node

        return nums

    def count_elements(self):
        return self.size


class DoublyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        super().add_at_beginning(value)  # wykonanie dla nadrzednej
        if self.head.next_node is not None:
            self.head.next_node.previous_node = (
                self.head
            )  # dopisujemy previousa tylko dla najnowszego wezla, bo poprzednie juz go posiadaja

    def add_at_end(self, value):
        old_tail = self.tail  # zapisujemy stary ogon...
        super().add_at_end(value)

        if old_tail is not None:
            self.tail.previous_node = old_tail  # ...wlasnie po to

    def remove_from_beginning(self):
        removed_value = super().remove_from_beginning()
        if self.head is not None:
            self.head.previous_node = None
        return removed_value

    # remove_from_end() dziedziczy po SinglyLinkedList

    def remove_value(self, value):
        # pusta lista
        if self.head is None:
            return None
        # lista n-elementowa
        current = self.head
        next_node = current.next_node
        if current.value == value:
            return self.remove_from_beginning()
        while next_node is not None:
            if next_node.next_node is not None:
                if next_node.value == value:
                    removed_value = next_node.value
                    next_node.next_node.previous_node = current
                    current.next_node = next_node.next_node
                    self.size -= 1
                    return removed_value
                else:
                    current = next_node
                    next_node = current.next_node
            elif next_node.next_node is None:
                if next_node.value == value:
                    return self.remove_from_end()
                else:
                    return None

    # metody find(), to_list() oraz count_elements() dziedzicza po liscie jednokierunkowej
    def to_list_reverse(self):
        wynik = []
        current = self.tail
        while current is not None:
            wynik.append(current.value)
            current = current.previous_node
        return wynik


class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.tail.next_node = self.head

    def add_at_end(self, value):
        super().add_at_end(value)
        self.tail.next_node = self.head

    def remove_from_beginning(self):
        if self.head is None:
            return None
        # mozna "przerwac" cykl, zadzialac tak jak na zwyklej liscie jednokierunkowej i potem zlozyc ponownie
        self.tail.next_node = None  # rozrywam cykl, wtedy lista na chwile stanie sie zwykla lista jednokierunkowa
        removed_value = super().remove_from_beginning()
        if self.head is not None:  # czy nie jest pusta?
            self.tail.next_node = self.head
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None
        self.tail.next_node = None
        removed_value = super().remove_from_end()
        if self.head is not None:
            self.tail.next_node = self.head
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None
        self.tail.next_node = None
        removed_value = super().remove_value(value)
        if self.head is not None:
            self.tail.next_node = self.head
        return removed_value

    def find(self, value):
        if self.head is None:
            return None
        self.tail.next_node = None
        wynik = super().find(value)
        self.tail.next_node = self.head
        return wynik

    def to_list(self):
        if self.head is None:
            return []
        self.tail.next_node = None
        wynik = super().to_list()
        self.tail.next_node = self.head
        return wynik

    # oczywiscie count_elements() jest dziedziczone


class CircularDoublyLinkedList(DoublyLinkedList):
    def add_at_beginning(self, value):
        super().add_at_beginning(value)
        self.head.previous_node = self.tail
        self.tail.next_node = self.head

    def add_at_end(self, value):
        super().add_at_end(value)
        self.head.previous_node = self.tail
        self.tail.next_node = self.head

    def remove_from_beginning(self):
        if self.head is None:
            return None

        # rozciecie cyklu
        self.head.previous_node = None
        self.tail.next_node = None

        removed_value = super().remove_from_beginning()
        if self.head is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None
        self.head.previous_node = None
        self.tail.next_node = None

        removed_value = super().remove_from_end()
        if self.head is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None
        self.head.previous_node = None
        self.tail.next_node = None
        removed_value = super().remove_value(value)
        if self.head is not None:
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        return removed_value

    def find(self, value):
        if self.head is None:
            return None
        self.head.previous_node = None
        self.tail.next_node = None
        found_value = super().find(value)
        self.tail.next_node = self.head
        self.head.previous_node = self.tail
        return found_value

    def to_list(self):
        if self.head is None:
            return []
        self.head.previous_node = None
        self.tail.next_node = None
        wynik = super().to_list()
        self.tail.next_node = self.head
        self.head.previous_node = self.tail
        return wynik

    # metoda count_elements() jest dziedziczona z DoublyLinkedList
    def to_list_reverse(self):
        if self.head is None:
            return []
        self.head.previous_node = None
        self.tail.next_node = None
        wynik = super().to_list_reverse()
        self.tail.next_node = self.head
        self.head.previous_node = self.tail
        return wynik


class QueueFIFO:
    def __init__(self):
        self.queue = SinglyLinkedList()

    def enqueue(self, value):
        self.queue.add_at_end(value)

    def dequeue(self):
        return self.queue.remove_from_beginning()

    def peek(self):
        if self.queue.head is None:
            return None
        return self.queue.head.value

    def to_list(self):
        return self.queue.to_list()

    def count_elements(self):
        return self.queue.count_elements()


class StackLIFO:
    def __init__(self):
        self.stack = SinglyLinkedList()

    def push(self, value):
        self.stack.add_at_beginning(value)

    def pop(self):
        return self.stack.remove_from_beginning()

    def to_list(self):
        return self.stack.to_list()

    def count_elements(self):
        return self.stack.count_elements()
