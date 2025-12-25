# -*- coding: utf-8 -*-

"""
 project 
 Analysis of student scores
"""



from numpy import random
import numpy as np

#marks= random.uniform(5,20,size=(5,30)) 
marks1= random.uniform(17,20,size=(4,30)) 
marks2= random.uniform(0,20,size=(1,30)) 
marks=np.concatenate((marks1,marks2))
marks=np.round(marks,2)
print(marks)

print("**************************")
avgColumn=np.mean(marks,axis=0)
print (f"َAverage per student ={avgColumn}")

print("**************************")

avgRow=np.mean(marks,axis=1)
print(f"Average per lesson={avgRow}")

print("**************************")

filter_arr=avgColumn>17
bestAvg=avgColumn[filter_arr]
bestAvg1=np.where(avgColumn>17)
print(f"the mark of Students(id) with a avg above 17 {bestAvg}")
print(f"the number of Students(id) with a avg above 17 {bestAvg1}")




    















