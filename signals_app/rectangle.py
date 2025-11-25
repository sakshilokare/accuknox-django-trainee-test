class Rectangle:
    def __init__(self, length: int, width: int):
        if not isinstance(length, int) or not isinstance(width, int):
            raise TypeError("Length and width must be integers")
        if length <= 0 or width <= 0:
            raise ValueError("Length and width must be positive integers")
        
        self.length = length
        self.width = width
        self._iter_index = 0
        self._iter_data = [
            {'length': self.length},
            {'width': self.width}
        ]
    
    def __iter__(self):
        self._iter_index = 0
        return self
    
    def __next__(self):
        if self._iter_index < len(self._iter_data):
            result = self._iter_data[self._iter_index]
            self._iter_index += 1
            return result
        raise StopIteration
    
    def __str__(self):
        return f"Rectangle(length={self.length}, width={self.width})"