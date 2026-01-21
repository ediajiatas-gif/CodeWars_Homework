# Even or Odd

def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Convert a Number to a String!
    
def number_to_string(num):
    str_num = str(num)
    return str_num

# Remove String Spaces

def no_space(x):
    return x.replace(' ' ,'')

# Vowel Count

def get_count(sentence):
    vowels = "aeiou"
    count = 0
    
    for char in sentence.lower():
        if char in vowels:
            count += 1
    return count