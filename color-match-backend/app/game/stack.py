class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None
    
class Stack:
    def __init__(self):
        self.top = None
        
    def clear(self):
        self.top = None
            
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        
    def pop(self):
        if self.is_empty():
            return None
            
        data = self.top.data
        node_to_remove = self.top
        self.top = self.top.next
        node_to_remove.next = None
        return data
    
    def is_empty(self) -> bool:
        return self.top is None
    
    def peek(self):
        return self.top.data if self.top is not None else None
     
    def to_list(self) -> list:
        # Return list from head to tail
        result = []
        current = self.top
        while current:
            result.append(current.data)
            current = current.next
        return result