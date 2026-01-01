import numpy as np

scores=np.array([[78,85,90],
                 [60,70,65],
                 [88,92,95],
                 [45,50,55],
                 [72,75,70]])

#average score per student
print("average per student")
print(f'student   ||   average')
for x in range(5):
    print(f'    {x+1}     ||   {np.mean(scores[x])}')

print()
#average score per subject
print("average per subject")
subjects=[" ","math","english","science"]
print(f'subject   ||   average')
for x in range(3):
    sub=subjects[x+1]
    print(f'    {sub}     ||   {np.mean(scores[:,0])}')
print()
#total for each student
totals=[]
for x in range(5):
    totals.append(np.sum(scores[x]))
print(f'max total ={np.max(totals)}')

#student who scored above 8 in all subjects
print(scores[scores>80])

#adding 5 bonus to everyone
plus_bonus=scores+5
print(plus_bonus)

#converting scores to percentage
avg_per_student=np.mean(scores,axis=1)
print(avg_per_student)