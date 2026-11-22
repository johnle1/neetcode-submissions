class Node:
    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.freq = 1
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        # Sentinel nodes for clean insertions/deletions
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left
        self.size = 0

    def insert_right(self, node: Node):
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node
        node.prev, node.next = prev, nxt
        self.size += 1

    def remove(self, node: Node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev
        self.size -= 1
        
    def pop_left(self) -> Node | None:
        # Removes and returns the LRU node (least recently used)
        if self.size == 0:
            return None
        lru = self.left.next
        self.remove(lru)
        return lru

class LFUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.size = 0
        self.min_freq = 0
        self.key_to_node = {} # Maps key -> Node
        self.freq_to_list = {} # Maps frequency -> DoublyLinkedList

    def _update_node(self, node: Node):
        freq = node.freq
        # Remove from current frequency list
        self.freq_to_list[freq].remove(node)
        
        # If the min_freq list is now empty, increment min_freq
        if self.min_freq == freq and self.freq_to_list[freq].size == 0:
            self.min_freq += 1
            
        # Increment node's frequency and add to the new list
        node.freq += 1
        new_freq = node.freq
        if new_freq not in self.freq_to_list:
            self.freq_to_list[new_freq] = DoublyLinkedList()
        
        self.freq_to_list[new_freq].insert_right(node)

    def get(self, key: int) -> int:
        if key not in self.key_to_node:
            return -1
            
        node = self.key_to_node[key]
        self._update_node(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return
            
        if key in self.key_to_node:
            node = self.key_to_node[key]
            node.val = value
            self._update_node(node)
        else:
            if self.size == self.cap:
                # Evict the LRU node from the min_freq list
                lru = self.freq_to_list[self.min_freq].pop_left()
                del self.key_to_node[lru.key]
                self.size -= 1
                
            # Create a new node with frequency 1
            new_node = Node(key, value)
            self.key_to_node[key] = new_node
            
            if 1 not in self.freq_to_list:
                self.freq_to_list[1] = DoublyLinkedList()
                
            self.freq_to_list[1].insert_right(new_node)
            self.min_freq = 1
            self.size += 1