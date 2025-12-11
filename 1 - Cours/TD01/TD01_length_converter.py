#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 19 08:28:09 2024

@author: alexandre
"""

FACTOR = {"meter_to_yard": 1.09361, "yard_to_meter": 0.9144, "nautical_mile_to_toise": 950.232}

def convert(current_length, target_length):
    
    length = current_length[0]
    old_unit = current_length[1]
    new_unit = target_length

    if old_unit == new_unit:
        return length
    elif old_unit != "meter" and old_unit != "yard" and old_unit != "nautical_mile":
        return None
    elif new_unit != "meter" and new_unit != "yard" and new_unit != "toise":
        return None
    else:
        resultat = length * FACTOR[f"{old_unit}_to_{new_unit}"]
        resultat = round(resultat, 2)
        print(resultat)
        return resultat


assert(convert((2.5, 'meter'), 'yard') == 2.73)
assert(convert((2.5, 'yard'), 'meter') == 2.29)
assert(convert((2.5, 'nautical_mile'), 'toise') == 2375.58)
assert(convert((2.5, 'meter'), 'pica') == None) # pica is a printer unit



