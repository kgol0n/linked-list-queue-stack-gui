import classes

# 1 - listy jednokierunkowe
print(f"---1. Lista jednokierunkowa---")
sll = classes.SinglyLinkedList()
assert sll.remove_value(3) == None
assert sll.find(4) == None
assert sll.to_list() == []
print("Pusta lista OK!")

sll.add_at_beginning(3)
assert sll.to_list() == [3]
assert sll.remove_value(3) == 3
assert sll.head is None
assert sll.tail is None
print("Jeden wezel OK!")

sll.add_at_beginning(4)
sll.add_at_end(9)
sll.add_at_end(2)
assert sll.to_list() == [4, 9, 2]
print("Wiele wezlow OK!")

sll = classes.SinglyLinkedList()
sll.add_at_beginning(4)
sll.add_at_end(9)
sll.add_at_end(4)
sll.add_at_end(2)
assert sll.find(4) == sll.head
sll.remove_value(4)
assert sll.to_list() == [9, 4, 2]
print("Duplikaty OK!")
assert sll.count_elements() == 3
print("Ilosc OK!")
print("SLL OK!")

# 2 - listy dwukierunkowe
print(f"---2. Lista dwukierunkowa---")
dll = classes.DoublyLinkedList()
assert dll.remove_value(3) == None
assert dll.find(4) == None
assert dll.to_list() == []
print("Pusta lista OK!")

dll.add_at_beginning(3)
assert dll.to_list() == [3]
assert dll.remove_value(3) == 3
assert dll.head is None
assert dll.tail is None
print("Jeden wezel OK!")

dll.add_at_beginning(4)
dll.add_at_end(9)
dll.add_at_end(2)
assert dll.to_list() == [4, 9, 2]
print("Kilka wezlow OK!")

dll = classes.DoublyLinkedList()
dll.add_at_beginning(4)
dll.add_at_end(9)
dll.add_at_end(4)
dll.add_at_end(2)
assert dll.find(4) == dll.head
dll.remove_value(4)
assert dll.to_list() == [9, 4, 2]
print("Dupkilaty OK!")

assert dll.to_list_reverse() == [2, 4, 9]
print("Odwrocona lista OK!")
print("DLL OK!")

# 3 - cykliczne listy jednokierunkowe
print(f"---3. Cykliczna lista jednokierunkowa---")
csll = classes.CircularSinglyLinkedList()
assert csll.remove_value(3) == None
assert csll.find(4) == None
assert csll.to_list() == []
print("Pusta lista OK!")

csll.add_at_beginning(3)
assert csll.to_list() == [3]
assert csll.remove_value(3) == 3
assert csll.head is None
assert csll.tail is None
print("Jeden wezel OK!")

csll.add_at_beginning(4)
csll.add_at_end(9)
csll.add_at_end(2)
assert csll.to_list() == [4, 9, 2]
print("Kilka wezlow OK!")

csll = classes.CircularSinglyLinkedList()
csll.add_at_beginning(4)
csll.add_at_end(9)
csll.add_at_end(4)
csll.add_at_end(2)
assert csll.find(4) == csll.head
csll.remove_value(4)
assert csll.to_list() == [9, 4, 2]
print("Dupkilaty OK!")

csll = classes.CircularSinglyLinkedList()
csll.add_at_beginning(4)
csll.add_at_end(9)
csll.add_at_end(2)
assert csll.find(99) is None
assert csll.to_list() == [4, 9, 2]
print("Cykle OK!")
print("CSLL OK!")

# 3 - cykliczna lista dwukierunkowa
print("---4. Cykliczna lista dwukierunkowa---")
cdll = classes.CircularDoublyLinkedList()
assert cdll.remove_value(3) == None
assert cdll.find(4) == None
assert cdll.to_list() == []
print("Pusta lista OK!")
cdll.add_at_beginning(3)
assert cdll.to_list() == [3]
assert cdll.remove_value(3) == 3
assert cdll.head is None
assert cdll.tail is None
print("Jeden wezel OK!")
cdll.add_at_beginning(4)
cdll.add_at_end(9)
cdll.add_at_end(2)
assert cdll.to_list() == [4, 9, 2]
print("Kilka wezlow OK!")
cdll = classes.CircularDoublyLinkedList()
cdll.add_at_beginning(4)
cdll.add_at_end(9)
cdll.add_at_end(4)
cdll.add_at_end(2)
assert cdll.find(4) == cdll.head
cdll.remove_value(4)
assert cdll.to_list() == [9, 4, 2]
print("Dupkilaty OK!")

cdll = classes.CircularDoublyLinkedList()
cdll.add_at_beginning(4)
cdll.add_at_end(9)
cdll.add_at_end(2)
assert cdll.find(99) is None
assert cdll.to_list() == [4, 9, 2]
assert cdll.to_list_reverse() == [2, 9, 4]
cdll.remove_from_beginning()
cdll.remove_from_end()
assert cdll.to_list() == [9]
print("Usuwanie OK!")
print("Cykle OK!")
print("CDLL OK!")

# 5 - kolejka FIFO
print("---5. Kolejka FIFO---")
fifo = classes.QueueFIFO()
fifo.enqueue(4)
assert fifo.peek() == 4
print("Pobieranie OK!")
fifo.enqueue(9)
fifo.enqueue(2)
assert fifo.to_list() == [4, 9, 2]
print("Kolejkowanie OK!")
fifo.dequeue()
fifo.dequeue()
assert fifo.to_list() == [2]
fifo.dequeue()
assert fifo.to_list() == []
assert fifo.dequeue() is None
print("Pobieranie z kolejki OK!")
print("FIFO OK!")

# stos LIFO
lifo = classes.StackLIFO()
lifo.push(4)
lifo.push(9)
lifo.push(2)
assert lifo.to_list() == [2, 9, 4]
print("Dodawanie OK!")
lifo.pop()
lifo.pop()
assert lifo.to_list() == [4]
lifo.pop()
assert lifo.to_list() == []
assert lifo.pop() is None
print("Usuwanie OK!")
print("LIFO OK!")
print("---WSZYSTKIE TESTY PRZEBIEGLY POMYSLNIE---")
