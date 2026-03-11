class Memory:
    def __init__(self, size, block_size):
        self.size = size
        self.block_size = block_size
        self.storage = [i for i in range(size)]

    def read_block(self, address):
        """
        Returnează un BLOC de date (listă), nu doar un byte.
        Aliniem adresa la începutul blocului.
        """

        start_addr = (address // self.block_size) * self.block_size
        end_addr = start_addr + self.block_size

        if end_addr > self.size:
            return [0] * self.block_size

        return self.storage[start_addr:end_addr]