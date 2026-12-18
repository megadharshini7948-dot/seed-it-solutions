"""
Problem: Q0.16 - Zero Padded Integer Formatting
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    a,b=map(int,input().split())
    print(f"{a}{b:017}")
    pass

if __name__ == '__main__':
    main()
