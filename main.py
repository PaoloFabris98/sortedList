import sortedList as s

def main():
    
    sl = s.SortedList()
    print("Aggiungo alcuni valori...")
    for v in [10, 3, 5, 8, 1]:
        sl.add(v)
        print(f"Aggiunto {v} → {sl.display()}")

    print("\nLista finale ordinata:")
    print(sl.display())

    print("\nPosizione dove andrebbe inserito 6:")
    print(sl.insert_position(6))

    print("\nCerco il valore 8:")
    print(sl.search(8))

    print("\nRimuovo il valore 5:")
    sl.remove(5)
    print(sl.display())

    print("\nRimuovo un valore che non esiste (99):")
    sl.remove(99)
    print(sl.display())
    
    
    
if __name__ == "__main__":
    main()