class FileSystem:

    def __init__(self):
        self.paths = {"": 0}
        

    def createPath(self, path: str, value: int) -> bool:
        if path in self.paths:
            return False
        
        parent = path.rsplit("/", 1)[0]

        if parent not in self.paths:
            return False
        
        self.paths[path] = value
        return True
        

    def get(self, path: str) -> int:
        return self.paths.get(path, -1)
        


# Your FileSystem object will be instantiated and called as such:
# obj = FileSystem()
# param_1 = obj.createPath(path,value)
# param_2 = obj.get(path)
