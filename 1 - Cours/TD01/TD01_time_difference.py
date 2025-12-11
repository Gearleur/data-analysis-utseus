#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 19 08:28:09 2024

@author: alexandre
"""

import pandas as pd

file_path = '/Users/alexandre/Documents/ecole/UTC/A24 - Shanghai/Advanced Data Analysis/1 - Cours/data.csv'
df = pd.read_csv(file_path)

df['start_time'] = pd.to_datetime(df['start_time'])
df['end_time'] = pd.to_datetime(df['end_time'])

df['duration'] = (df['end_time'] - df['start_time']).dt.total_seconds() / 60

average_duration = df['duration'].mean()

print(f'the average travel lasts {average_duration:.2f}')



