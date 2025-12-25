# -*- coding: utf-8 -*-
"""
Created on Wed Dec 24 20:00:21 2025

@author: bgc
"""

from numpy import random
import numpy as np

temperature=random.uniform(-5,40,size=365)
temperature=np.round(temperature,2)
print(temperature)

maxDegree=np.max(temperature)
minDegree=np.min(temperature)
avgDegree=np.mean(temperature)

more30Degree=temperature[temperature>30]

print(f"avg is{avgDegree}")

print(f"the hottest day is{maxDegree}")
print(f"the coldest of degree is{minDegree}")
print(f"the degree of days which are more than 30 degree {more30Degree}")

