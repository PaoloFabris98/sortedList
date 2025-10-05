import bisect as b

class SortedList:
    def __init__(self):
        self.sorted_list = []
        
    def add(self,value):
        self.sorted_list.sort()
        b.insort(self.sorted_list, value)
        
    def remove(self,value):
        try:
            self.sorted_list.remove(value)
        except Exception as e:
            print(e)
            
    def search(self,value):
        temp = self.sorted_list.index(value)
        return self.sorted_list[temp]
    
    def insert_position(self,value):
        return b.bisect_left(self.sorted_list, value)
    
    def display(self):
        return self.sorted_list