from collections import OrderedDict


def lru_cache_get(cache: OrderedDict, key, max_size=128):
    if key not in cache:
        return -1

    cache.move_to_end(key)
    if len(cache) > max_size:
        cache.popitem(last=False)
    return cache[key]

    # return cached value and move key to most-recently-used,

    # evicting the least-recently-used entry when max_size is exceeded

    # implement the logic
