class Node:
    def __init__(self,key,value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.dict = {}
        self.head = Node(0,0)
        self.tail = Node(0,0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self,node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def add_to_tail(self,node):
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node


    def get(self, key: int) -> int:
        if key not in self.dict:
            return -1
        node = self.dict[key]
        self.remove(node)
        self.add_to_tail(node)
        return node.value 

    def put(self, key: int, value: int) -> None:
        
        if key in self.dict:
            node = self.dict[key]
            self.remove(node)
            node.value = value
        else:
            node = Node(key,value)
            self.dict[key] = node
        self.add_to_tail(node)   
        
        if len(self.dict) > self.capacity:
            lru = self.head.next
            self.remove(lru)
            self.dict.pop(lru.key)
        
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
