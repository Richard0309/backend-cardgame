class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None
        self.prev = None

class CircularQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        
    def is_empty(self) -> bool:
        return self.head is None
    
    def clear(self):
        self.head = None
        self.tail = None
         
    def enqueue_rear(self, data):
        new_node = Node(data)
        new_node.prev = new_node
        new_node.next = new_node
        
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = self.head
            new_node.prev = self.tail
            self.tail.next = new_node
            self.head.prev = new_node
            self.tail = new_node
            
    def enqueue_front(self, data):
        new_node = Node(data)
        new_node.prev = new_node
        new_node.next = new_node
        
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            new_node.prev = self.tail
            self.head.prev = new_node
            self.head = new_node
            self.tail.next = self.head
    
    def dequeue_front(self):
        if self.is_empty():
            return None
            
        data = self.head.data
        node_to_remove = self.head
        
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = self.tail
            self.tail.next = self.head
            node_to_remove.next = None
            node_to_remove.prev = None
            
        return data
    
    def dequeue_rear(self):
        if self.is_empty():
            return None
            
        data = self.tail.data
        node_to_remove = self.tail
        
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = self.head
            self.head.prev = self.tail
            node_to_remove.next = None
            node_to_remove.prev = None
            
        return data
    
    def peek_front(self):
        return self.head.data if self.head else None
    
    def peek_rear(self):
        return self.tail.data if self.tail else None

    # Json Serialization
    def to_list(self) -> list:
        if self.is_empty():
            return []
            
        result = []
        current = self.head
        while True:
            result.append(current.data)
            current = current.next
            if current == self.head:
                break
        return result