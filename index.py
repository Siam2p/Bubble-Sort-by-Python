import time

arr = [32,7,23,43,56,32,34,28,13]

temp = 0

for i in range (len(arr)):
  for j in range (i+1, len(arr)):
    if (arr[i]>arr[j]):
      temp = arr[i]
      arr[i] = arr[j]
      arr[j] = temp
    j =+ j
  i=+i
  
print(arr)