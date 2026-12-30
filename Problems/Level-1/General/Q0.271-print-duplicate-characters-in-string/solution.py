"""
Problem: Q0.271 - Print Duplicate Characters in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

s=input().lower()
result=[]
for ch in s:
  if s.count(ch)>1 and ch not in result and ch!=' ':
    result.append(ch)
print(*result)
