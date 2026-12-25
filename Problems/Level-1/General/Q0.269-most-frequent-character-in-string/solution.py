"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

s=input()
count={}
for ch in s:
  if ch !=" ":
    count[ch]=count.get(ch,0)+1
max_char=max(count,key=count.get)
print(max_char+":"+str(count[max_char]))
