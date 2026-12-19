"""
Problem: Q0.28 - Maximum of Three Numbers using Ternary
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-19
Language: python
"""

a,b,c=map(int,input().split())
max_num=a if a>b and a>c else (b if b>c else c)
print(max_num)
