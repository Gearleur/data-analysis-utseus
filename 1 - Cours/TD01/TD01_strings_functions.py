#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 19 08:28:09 2024

@author: alexandre
"""

def add_comma(a_string):
    result = ", ".join(a_string.split())
    return result
    # example: add_comma("John Peter Jude") => "John, Peter, Jude"

def belongs_to(a_string, a_word):
    result = a_string.find(a_word)
    if result == -1:
        print(a_word," n'existe pas!")
        return False
    else:
        return True
    # example: belongs_to("hey jude", "jude") => True

def count_repetition(a_string, a_substring):
    count = 0
    for i in range(len(a_string)):
        if a_string[i] == a_substring:
            count+=1
    return count
    # example: count_repetition("000123000123", "0") => 6

def is_a_question(a_string):
    if a_string[-1] == "?":
        return True
    else:
        return False
    # example: is_a_question("How are you?") => True

def remove_surrounding_whitespaces(a_string):
    result = a_string.split()
    return " ".join(result)
    # example: delete_surrounding_whitespaces("  hey yo  ") => "hey yo"

def replace(initial_string, old_letter, new_letter):
    result = initial_string.replace(old_letter, new_letter)
    return result
    # example: replace("casanova", "a", "o") => "cosonovo"

def full_description_concatenation(first_name, last_name, age):
    First = first_name.capitalize()
    Last = last_name.capitalize()
    result = First + " " + Last + " is " + str(age)
    return result
    # example: full_description_concatenation("john", "doe", 33) => "John Doe is 33"

def full_description_formatting(first_name, last_name, age):
    result = "{} {} is {}".format(first_name.capitalize(), last_name.capitalize(), age)
    return result
    # example: full_description_formatting("john", "doe", 33) => "John Doe is 33
    
    
assert(add_comma('Shanghai Beijing Nanjing') == 'Shanghai, Beijing, Nanjing')
assert(belongs_to('I love Shanghai University', 'Shanghai') == True)
assert(count_repetition('石室詩士施氏，嗜獅，誓食十獅。施氏時時適市視獅。十時，適十獅適市。是時，適施氏適市。氏視是十獅，恃矢勢，使是十獅逝世','十') == 5)
assert(is_a_question('are you OK? ') == False)
assert(is_a_question('are you OK?') == True)
assert(remove_surrounding_whitespaces('   I love Wechat typing        ') == 'I love Wechat typing')
assert(replace('whole','o','a') == 'whale')
assert(full_description_concatenation('gwynne','shotwell','58') == 'Gwynne Shotwell is 58')
assert(full_description_formatting('gwynne','shotwell','58') == 'Gwynne Shotwell is 58')

