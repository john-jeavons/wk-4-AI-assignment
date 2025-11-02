# manual_sort.py
import time
import random
import string

def generate_data(n=100_000):
    return [
        {
            'id': i,
            'name': ''.join(random.choices(string.ascii_letters, k=8)),
            'score': random.randint(0, 1000)
        }
        for i in range(n)
    ]

def sort_dicts_by_key_manual(dict_list, key):
    """Manual implementation using lambda."""
    return sorted(dict_list, key=lambda d: d[key])

# Run benchmark
if __name__ == "__main__":
    print("Running MANUAL implementation (lambda)...")
    data = generate_data()
    
    start = time.perf_counter()
    sorted_data = sort_dicts_by_key_manual(data, 'score')
    duration = time.perf_counter() - start
    
    print(f"Manual sort completed in: {duration:.4f} seconds")
    print("First 3 entries:", sorted_data[:3])