import timeit

def build_shift_table(pattern):
    """
    Build the shift table for Boyer-Moore algorithm.

    Parameters:
        pattern(str): Pattern to search for

    Returns:
        dict: Shift table for bad character rule
    """
    table = {}
    length = len(pattern)
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    table.setdefault(pattern[-1], length)
    return table


def boyer_moore_search(text, pattern):
    """
    Boyer-Moore substring search algorithm.

    Parameters:
        text(str): Text to search in
        pattern(str): Pattern to search for

    Returns:
        int: Index of first occurrence, or -1 if not found
    """
    shift_table = build_shift_table(pattern)
    i = 0
    while i <= len(text) - len(pattern):
        j = len(pattern) - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        if j < 0:
            return i
        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))
    return -1


def compute_lps(pattern):
    """
    Compute longest prefix suffix array for KMP algorithm.

    Parameters:
        pattern(str): Pattern to compute LPS for

    Returns:
        list: LPS array
    """
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp_search(text, pattern):
    """
    Knuth-Morris-Pratt substring search algorithm.

    Parameters:
        text(str): Text to search in
        pattern(str): Pattern to search for

    Returns:
        int: Index of first occurrence, or -1 if not found
    """
    lps = compute_lps(pattern)
    i = j = 0
    while i < len(text):
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == len(pattern):
            return i - j
        elif i < len(text) and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1


def polynomial_hash(s, base=256, modulus=101):
    """
    Compute polynomial rolling hash for Rabin-Karp.

    Parameters:
        s(str): String to hash
        base(int): Base for polynomial hash
        modulus(int): Modulus for hash computation

    Returns:
        int: Hash value
    """
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        hash_value = (hash_value + ord(char) * (base ** (n - i - 1))) % modulus
    return hash_value


def rabin_karp_search(text, pattern):
    """
    Rabin-Karp substring search algorithm.

    Parameters:
        text(str): Text to search in
        pattern(str): Pattern to search for

    Returns:
        int: Index of first occurrence, or -1 if not found
    """
    substring_length = len(pattern)
    text_length = len(text)
    base = 256
    modulus = 101

    if substring_length > text_length:
        return -1

    pattern_hash = polynomial_hash(pattern, base, modulus)
    text_hash = polynomial_hash(text[:substring_length], base, modulus)

    h_multiplier = pow(base, substring_length - 1) % modulus

    for i in range(text_length - substring_length + 1):
        if pattern_hash == text_hash:
            if text[i:i + substring_length] == pattern:
                return i
        if i < text_length - substring_length:
            text_hash = (text_hash - ord(text[i]) * h_multiplier) % modulus
            text_hash = (text_hash * base + ord(text[i + substring_length])) % modulus
            if text_hash < 0:
                text_hash += modulus
    return -1


def read_file(filepath):
    """
    Read text file content.

    Parameters:
        filepath(str): Path to file

    Returns:
        str: File content
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()


def measure_time(func, text, pattern, number=5):
    """
    Measure execution time of search function.

    Parameters:
        func(function): Search function to measure
        text(str): Text to search in
        pattern(str): Pattern to search for
        number(int): Number of repetitions

    Returns:
        float: Average execution time
    """
    timer = timeit.Timer(lambda: func(text, pattern))
    total_time = timer.timeit(number=number)
    return total_time / number


def run_benchmark():
    """
    Run benchmark on article files.
    """
    # read files
    article1 = read_file('article1.txt')
    article2 = read_file('article2.txt')

    # patterns to search
    patterns = {
        "existing_1": "алгоритм",
        "existing_2": "структури даних",
        "fictional": "цей текст точно не існує в жодній статті"
    }

    # algorithms
    algorithms = {
        "Boyer-Moore": boyer_moore_search,
        "KMP": kmp_search,
        "Rabin-Karp": rabin_karp_search
    }

    # articles
    articles = {
        "Article 1": article1,
        "Article 2": article2
    }

    print("=" * 70)
    print("SUBSTRING SEARCH ALGORITHMS COMPARISON")
    print("=" * 70)

    results = {}

    for article_name, text in articles.items():
        print(f"\n{article_name} ({len(text)} characters)")
        print("-" * 70)
        results[article_name] = {}

        for pattern_type, pattern in patterns.items():
            print(f"\nPattern: '{pattern}' ({pattern_type})")
            results[article_name][pattern_type] = {}

            for algo_name, algo_func in algorithms.items():
                time_taken = measure_time(algo_func, text, pattern)
                position = algo_func(text, pattern)
                results[article_name][pattern_type][algo_name] = time_taken
                found = f"found at {position}" if position != -1 else "not found"
                print(f"  {algo_name:15} {time_taken:.8f} sec ({found})")

    # summary
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)

    for article_name in articles.keys():
        print(f"\n{article_name}:")
        article_results = results[article_name]
        
        algo_totals = {name: 0.0 for name in algorithms}
        for pattern_type in article_results:
            for algo_name, time_val in article_results[pattern_type].items():
                algo_totals[algo_name] += time_val
        
        fastest = min(algo_totals.items(), key=lambda x: x[1])
        for algo_name, total in sorted(algo_totals.items(), key=lambda x: x[1]):
            marker = " <-- FASTEST" if algo_name == fastest[0] else ""
            print(f"  {algo_name:15} {total:.8f} sec (total){marker}")

    # overall
    print("\n" + "-" * 70)
    print("OVERALL (both articles):")
    
    overall_totals = {name: 0.0 for name in algorithms}
    for article_name in results:
        for pattern_type in results[article_name]:
            for algo_name, time_val in results[article_name][pattern_type].items():
                overall_totals[algo_name] += time_val

    fastest_overall = min(overall_totals.items(), key=lambda x: x[1])
    for algo_name, total in sorted(overall_totals.items(), key=lambda x: x[1]):
        marker = " <-- FASTEST" if algo_name == fastest_overall[0] else ""
        print(f"  {algo_name:15} {total:.8f} sec (total){marker}")

    print("\n" + "=" * 70)
    print(f"WINNER: {fastest_overall[0]}")
    print("=" * 70)

    return results


if __name__ == "__main__":
    run_benchmark()