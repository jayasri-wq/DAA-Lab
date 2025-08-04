def search(pat, txt):
    n = len(txt)
    m = len(pat)
    
    # Iterate over every possible starting index
    for i in range(n - m + 1):
        # Check if substring matches the pattern
        if txt[i:i + m] == pat:
            print("Pattern found at index", i)

# Example Usage
txt = "ababcababcabc"
pat = "abc"
search(pat, txt)
