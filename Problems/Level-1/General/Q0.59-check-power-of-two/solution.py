"""
Problem: Q0.59 - Check Power of Two
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-19
Language: python
"""

n=int(input())
r=1
while r<n:
  r=r*2
if (r==n):
  print("YES")
else:
  print("NO")
