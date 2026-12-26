
input_string = input()

char_frequencies = {char: 0 for char in input_string} #O(n)

for char in input_string:                             #O(n)
    char_frequencies[char] += 1

stringlen_is_odd = (len(input_string)%2)
odd_frequencies = 0
for char in char_frequencies.keys():
    frequency = char_frequencies[char]
    odd_frequencies += 1 if (frequency%2) else 0
    if odd_frequencies > stringlen_is_odd:
        break

if odd_frequencies>stringlen_is_odd:
    print("NO SOLUTION")
    exit()

palindrome = []
odd_frequency_char = None
for char in char_frequencies.keys():
    frequency = char_frequencies[char]
    half = frequency//2
    odd_frequency_char = char if (frequency%2) else odd_frequency_char
    for _ in range(frequency // 2):
        palindrome.append(char)
palindrome.append(odd_frequency_char) if odd_frequency_char else None
palindrome += list(reversed(palindrome)) if odd_frequency_char is None else list(reversed(palindrome[:-1]))
print("".join(palindrome))
