def even_chars(s):
    result = ""
    for i in range(len(s)):
        if i % 2 == 0:   
            result += s[i]
    return result


assert even_chars("Hello") == "Hlo"
assert even_chars("Python 3.13") == "Pto 1"
assert even_chars("") == ""
assert even_chars("a") == "a"
assert even_chars("abcd") == "ac"
assert even_chars("programming") == "pogami"

print("Barcha testlar muvaffaqiyatli o'tdi!")
