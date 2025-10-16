#N2 = 64
#
# start,finish = 5,10
# arr = [0]*(finish+1)
# arr[start] = 1
#
# for x in range(start, finish):
#     arr[x+1]+=arr[x]
#     if x+2<=finish:
#         arr[x+2]+=arr[x]
# print(arr[finish]**2)


# #N3 = 247
# start,finish = 3,12
# arr = [0]*(finish+1)
# arr[start] = 1
#
# for x in range(start, finish):
#     arr[x+1]+=arr[x]
#     if x+3 <= finish: arr[x+3] += arr[x]
# temp = arr[finish]
#
# start,finish = 12,20
# arrTemp = [0]*(finish+1)
# arrTemp[start] = 1
#
# for x in range(start, finish):
#     arrTemp[x+1]+=arrTemp[x]
#     if x+3 <= finish: arrTemp[x+3] += arrTemp[x]
# print(temp*arrTemp[finish])
#


#N4 = 2196
# start, finish = 22,2
# arr = [0]*(start+1)
# arr[start] = 1
#
# for x in range(start, finish, -1):
#     arr[x-1] +=arr[x]
#     if x-3>=finish: arr[x-3]+=arr[x]
#     if x//3 >= finish: arr[x//3]+=arr[x]
# print(arr)


# #N5 = 96
# start, finish = 3,15
# ignore = 10
# arr = [0]*(finish+1)
# arr[start] = 1
#
# for x in range(start, finish):
#     arr[x+1] +=arr[x]
#     if x+3 <= finish: arr[x+3]+=arr[x]
#     arr[ignore] = 0
# temp = arr[finish]
#
#
# start, finish = 15,20
# arrTemp = [0]*(finish+1)
# arrTemp[start] = 1
#
# for x in range(start, finish):
#     arrTemp[x+1] +=arrTemp[x]
#     if x+3 <= finish: arrTemp[x+3]+=arrTemp[x]
#     arrTemp[ignore] = 0
# print(arrTemp[finish]* temp)
#

#N8 = 55
# #
# start,finish = 4,12
# arr = [0]*(finish+1)
# arr[start] = 1
#
# for x in range(start, finish):
#     arr[x+1]+=arr[x]
#     if x+2<=finish:arr[x+2]+=arr[x]
# print(arr[12]+arr[11])


#N9 = 377
#
# start, finish = 3,15
# arr = [0]*(finish+1)
# arr[start]= 1
#
# for x in range(start, finish):
#     arr[x+1] += arr[x]
#     if x+2 <= finish:arr[x+2]+=arr[x]
# print(arr[14]+arr[15])


#N10 = 1157
#
# start, finish = 5,11
# arr = [0]*(finish+1)
# arr[start] = 1
#
# for x in range(start, finish):
#     arr[x+1] += arr[x]
#     if x+2<=finish: arr[x+2]+= arr[x]
#     if x*3<= finish: arr[x*3]+=arr[x]
# temp = arr[finish]
#
#
# start, finish = 11,26
# arrTemp = [0]*(finish+1)
# arrTemp[start] = 1
#
# for x in range(start, finish):
#     arrTemp[x+1] += arrTemp[x]
#     if x+2<=finish: arrTemp[x+2]+= arrTemp[x]
#     if x*3<= finish: arrTemp[x*3]+=arrTemp[x]
#     arrTemp[13] = 0
#     arrTemp[15] = 0
# print(arrTemp[finish]*temp)
#

#N11 = 19
#
# start = 1
# finish = 175
# arr = [0]*(finish+1)
# arr[start] = 1
#
# for x in range(start,50):
#      arr[x+1]+=arr[x]
#      arr[x+5]+=arr[x]
#      arr[x*3]+=arr[x]
# print(arr.index(175))


#N12 = 37
# start, finish = 3,27
# arr = [[0]*(finish+1) for i in range(8)]
# arr[0][start] = 1
#
# for x in range(7):
#     for y in range(start, finish):
#         arr[x+1][y+1]+=arr[x][y]
#         if y+4<=finish:arr[x+1][y+4]+=arr[x][y]
#         if y*2<=finish: arr[x+1][y*2]+=arr[x][y]
# print(arr[7][finish])

