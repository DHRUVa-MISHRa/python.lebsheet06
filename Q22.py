list = [1,2,2,3,3,3,4,4,4,4,5] 
duplicates ={x for x in list if list.count(x) > 1}
print(duplicates)