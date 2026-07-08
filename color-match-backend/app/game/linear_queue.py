class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None
    
class LinearQueue:
    def __init__(self):
        self.head = None
        self.tail = None
         
    def is_empty(self) -> bool:
        return self.head is None
    
    def clear(self):
        self.head = None
        self.tail = None
        
    def enqueue(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
            
    def peek(self):
        return self.head.data if self.head else None
    
    def dequeue(self):
        if self.is_empty():
            return None
            
        data = self.head.data
        node_to_remove = self.head
        self.head = self.head.next
        node_to_remove.next = None
        
        if self.head is None:
            self.tail = None
            
        return data
    
    def to_list(self) -> list:
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result