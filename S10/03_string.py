a = [1, 2, 3, 4]


def is_countain_vowel(vowel, n):
    for v in vowel:
        if v == n:
            return True
    return False

new_name = ""
my_name= "Ghazaleh Mahmoudi"
vowel = "AIOUEaioue"
vowel= ["A", "I", "O", "U", "E", "a", "i", "o", "u","e"]

for n in my_name:
    if is_countain_vowel(vowel, n):
    # if n == 'a':
        continue
    else:
        new_name+=n

print(new_name)


