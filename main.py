from memory import Memory
from cache import DirectMappedCache
from gui import ModernCacheApp


def main():
    print("Se inițializează simularea...")
    memory = Memory(size=256, block_size=4)
    cache = DirectMappedCache(cache_size=8, block_size=4, address_bits=8)
    app = ModernCacheApp(memory, cache)
    app.mainloop()


if __name__ == '__main__':
    main()