from block import CacheLine
import math
import time


class DirectMappedCache:

    def __init__(self, cache_size=8, block_size=4, address_bits=8):
        self.cache_size = cache_size
        self.block_size = block_size
        self.address_bits = address_bits

        self.num_lines = cache_size
        self.lines = [CacheLine(block_size) for _ in range(self.num_lines)]

        self.offset_bits = int(math.log2(block_size))
        self.index_bits = int(math.log2(self.num_lines))
        self.tag_bits = address_bits - self.index_bits - self.offset_bits

        self.hits = 0
        self.misses = 0
        self.evictions = 0

    def decode_address(self, address):

        offset_mask = (1 << self.offset_bits) - 1
        index_mask = (1 << self.index_bits) - 1

        offset = address & offset_mask
        index = (address >> self.offset_bits) & index_mask
        tag = (address >> (self.offset_bits + self.index_bits)) & ((1 << self.tag_bits) - 1)
        return tag, index, offset

    def access(self, address, memory_data=None):
        tag, index, offset = self.decode_address(address)
        line = self.lines[index]

        if line.valid and line.tag == tag:
            # HIT
            self.hits += 1
            return True, line.data[offset], None
        else:
            # MISS
            self.misses += 1
            evicted = None
            if line.valid:
                evicted = (line.tag, line.data)
                self.evictions += 1

            new_data = memory_data if memory_data else [address + i for i in range(self.block_size)]
            line.load(tag, new_data, timestamp=time.time())

            return False, new_data[offset], evicted

    def clear(self):
        for line in self.lines:
            line.invalidate()
        self.hits = self.misses = self.evictions = 0

    def dump(self):
        print(f"Cache state: (Hits={self.hits}, Misses={self.misses}, Evictions={self.evictions})")
        for i, line in enumerate(self.lines):
            print(f"  Index {i:02d}: {line}")
