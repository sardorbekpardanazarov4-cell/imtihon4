def count_unique_values(s):
    
    if s.strip() == "":
        return 0
    
    numbers = list(map(int, s.split()))
    return len(set(numbers))
