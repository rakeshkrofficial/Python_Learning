list1 = [1,2,'hello',6.7,'yaar',"Apple", "Banana",77, "Mango",56]

print(list1[2:])
print(list1[3:6])

print(list1[-2:])      # access last 2 element

print(list1[-3:-9])    # give empty list

print(list1[-6:-2])



# nested list 

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]


print(matrix[1:3][1:2])  # statement is execute but answer is deffrent of accepection because first [1:3] gives = [[4,5,6],[7,8,9]]  and [4,5,6] is make 0 index so [1:2] gives [7,8,9]

# slove this problem using list comprehension

result = [row[1:3] for row in matrix[1:3]]
print(result)


for i in matrix[1:]:
    print(i[1:])