class HashTable:
    """
    Hash table with chaining for collision resolution.
    """
    
    def __init__(self, size):
        """
        Initialize hash table with given size.

        Parameters:
            size(int): Number of buckets in hash table
        """
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        """
        Compute hash index for a key.

        Parameters:
            key: Key to hash

        Returns:
            int: Hash index
        """
        return hash(key) % self.size

    def insert(self, key, value):
        """
        Insert or update key-value pair.

        Parameters:
            key: Key to insert
            value: Value to associate with key

        Returns:
            bool: True if successful
        """
        key_hash = self.hash_function(key)
        key_value = [key, value]

        if self.table[key_hash] is None:
            self.table[key_hash] = list([key_value])
            return True
        else:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    pair[1] = value
                    return True
            self.table[key_hash].append(key_value)
            return True

    def get(self, key):
        """
        Retrieve value by key.

        Parameters:
            key: Key to search

        Returns:
            Value associated with key, or None if not found
        """
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    return pair[1]
        return None

    def delete(self, key):
        """
        Delete key-value pair from hash table.

        Parameters:
            key: Key to delete

        Returns:
            bool: True if key was found and deleted, False otherwise
        """
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for i, pair in enumerate(self.table[key_hash]):
                if pair[0] == key:
                    del self.table[key_hash][i]
                    return True
        return False


if __name__ == "__main__":
    # test hash table
    H = HashTable(5)
    H.insert("apple", 10)
    H.insert("orange", 20)
    H.insert("banana", 30)

    print("=" * 40)
    print("Hash Table Test")
    print("=" * 40)

    print(f"get('apple'): {H.get('apple')}")
    print(f"get('orange'): {H.get('orange')}")
    print(f"get('banana'): {H.get('banana')}")

    print("-" * 40)
    print(f"delete('apple'): {H.delete('apple')}")
    print(f"get('apple'): {H.get('apple')}")

    print("-" * 40)
    print(f"delete('grape'): {H.delete('grape')}")

    print("=" * 40)