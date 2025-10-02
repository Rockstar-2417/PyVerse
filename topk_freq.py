from collections import Counter

def top_k_frequency(items, k):
    counter = Counter(items)
    return counter.most_common(k)

def main():
    print("Top-K Frequency Finder 📊")
    print("Enter items separated by spaces (e.g., a b a c a b)")
    print("Type 'exit' to quit.\n")
    
    while True:
        inp = input("Enter items: ")
        if inp.lower() == 'exit':
            print("Exiting Top-K Frequency Finder.")
            break
        items = inp.split()
        k_input = input("Enter K: ")
        if not k_input.isdigit():
            print("Invalid K. Using default K=3")
            k = 3
        else:
            k = int(k_input)
        result = top_k_frequency(items, k)
        print(f"Top {k} frequent items:", result)

if __name__ == "__main__":
    main()
