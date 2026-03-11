class CacheLine:
    def __init__(self, block_size):
        self.valid = False
        self.tag = 0
        self.data = [0] * block_size 
        self.timestamp = 0

    def load(self, tag, data, timestamp):
        self.valid = True
        self.tag = tag
        self.data = data
        self.timestamp = timestamp

    def invalidate(self):
        self.valid = False
        self.tag = 0
        self.data = [0] * len(self.data)

    def __str__(self):
        return f"[V:{int(self.valid)} T:{self.tag} D:{self.data}]"