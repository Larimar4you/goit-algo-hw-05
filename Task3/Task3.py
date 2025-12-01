import timeit


# Алгоритм КМП
def kmp_search(text, pattern):
    if not pattern:
        return 0
    lps = [0] * len(pattern)
    j = 0

    # Preprocess
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j
            i += 1
        elif j > 0:
            j = lps[j - 1]
        else:
            i += 1

    # Search
    i = j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
        if j == len(pattern):
            return i - j
        elif i < len(text) and text[i] != pattern[j]:
            if j > 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1


# Алгоритм Боєра-Мурра
def bm_search(text, pattern):
    m = len(pattern)
    n = len(text)
    if m == 0:
        return 0

    bad_char = {pattern[i]: i for i in range(m)}

    s = 0
    while s <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1
        if j < 0:
            return s
        else:
            s += max(1, j - bad_char.get(text[s + j], -1))
    return -1


# Алгоритм Рабіна-Карпа
def rk_search(text, pattern):
    d = 256
    q = 101
    m = len(pattern)
    n = len(text)

    if m == 0:
        return 0
    h = pow(d, m - 1) % q
    p = t = 0

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for s in range(n - m + 1):
        if p == t:
            if text[s : s + m] == pattern:
                return s
        if s < n - m:
            t = (d * (t - ord(text[s]) * h) + ord(text[s + m])) % q
            if t < 0:
                t += q
    return -1


def measure(text, sub):
    return {
        "KMP": timeit.timeit(lambda: kmp_search(text, sub), number=100),
        "BM": timeit.timeit(lambda: bm_search(text, sub), number=100),
        "RK": timeit.timeit(lambda: rk_search(text, sub), number=100),
    }


with open("stat1.txt", "r", encoding="utf-8") as f:
    text1 = f.read()

with open("stat2.txt", "r", encoding="utf-8") as f:
    text2 = f.read()


sub_real = "алгоритм"
sub_fake = "qwerty123"

print("Стаття 1, реальний підрядок:")
print(measure(text1, sub_real))

print("Стаття 1, вигаданий підрядок:")
print(measure(text1, sub_fake))

print("Стаття 2, реальний підрядок:")
print(measure(text2, sub_real))

print("Стаття 2, вигаданий підрядок:")
print(measure(text2, sub_fake))

# python Task3.py
"""
Стаття 1, реальний підрядок:
{'KMP': 0.01292410001042299, 'BM': 0.0025077000027522445, 'RK': 0.013335399999050424}
Стаття 1, вигаданий підрядок:
{'KMP': 0.6319956000079401, 'BM': 0.09754640000755899, 'RK': 0.7637283999938518}
Стаття 2, реальний підрядок:
{'KMP': 0.16310900001553819, 'BM': 0.033416999998735264, 'RK': 0.16637369999079965}
Стаття 2, вигаданий підрядок:
{'KMP': 0.8316864000225905, 'BM': 0.12509409998892806, 'RK': 1.0240033000009134}

"""
