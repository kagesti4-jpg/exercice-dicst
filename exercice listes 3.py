# ------------------exercice 1--------------------------------------
# input_numbers = [4,9,11,-23,6,-4]
# Pnumber= sum(number for number in input_numbers 
#              if number>0)
# print(Pnumber)
# ------------------- exercice 2 --------------------------------
results={
    "bassem":14,
    "chakib":10,
    "fadi":12,
    "yasser":17
}
la_note=0
student=""
for score in results:
    if results[score] > la_note:
        la_note = results[score]
        student = score
        
print(student)        