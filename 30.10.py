from string import ascii_lowercase, ascii_uppercase
def convert_to(number, base):
    alphabet = "0123456789"+ascii_lowercase+ascii_uppercase+"#$"
    temp = ''
    while number>0:
        temp = alphabet[number%base] + temp
        number //= base
    return temp

#1 = 25
# def F(s,n):
#     if s == n: return 1
#     if s>n: return 0
#     return F(s+1,n)+F(s+3,n)+F(s+6,n)
# print(F(21,30))

#2 = 64
# def F(s,n):
#     if s == n: return 1
#     if s>n: return 0
#     return F(s+1,n)+F(s+2,n)
# print(F(5,10)*F(10,15))
#
#N3 = 247
# def F(s,n):
#     if s == n: return 1
#     if s>n: return 0
#     return F(s+1,n)+F(s+3,n)
# print(F(3,12)*F(12,20))

#4 = 2196
# def F(s,n):
#     if s == n: return 1
#     if s<n: return 0
#     return F(s-1,n)+F(s-3,n)+F(s//3,n)
# print(F(22,2))

# #5 = 96
# def F(s,n):
#     if s == 10: return 0
#     if s == n: return 1
#     if s>n: return 0
#     return F(s+1,n )+F(s+3,n)
# print(F(3,15)*F(15,20))

# #N6 = 120
# def F(s,n):
#     if s == 25: return 0
#     if s == n: return 1
#     if s>n: return 0
#     return F(s+1,n)+F(s*2,n)+F(s*3,n)
# print(F(3,12)*F(12,46))

#N7 = 17
# def F(s,n,p):
#     if s == n: return 1
#     if s>n: return 0
#     return F(s+1,n,True)+F(s*2,n,False)
# print(F(3,9,True)+F(3,19,True))
#

#N 8 = 55
# def F(s,n):
#
#     if s == n:  return 1
#     if s>n: return 0
#     return F(s+1,n)+F(s+2,n)
# print(F(4,12)+F(4,11))

#N10 = 1157
#
# def F(s,n):
#     if s == 13 or s == 15: return 0
#     if s == n: return 1
#     if s>n: return 0
#     return F(s+1,n)+F(s+2,n)+F(s*3,n)
# print(F(5,11)*F(11,26))


#N11 = 19

# def F(s,n):
#     if s == n: return 1
#     if s>n: return 0
#     return F(s+1,n)+F(s+5,n)+F(s*3,n)
# for x in range(1,1000):
#     if F(1,x) == 175:
#         print(x)
#         break

#N12 = 37
# count_= 0
# for x1 in "123":
#     for x2 in "123":
#         for x3 in "123":
#             for x4 in "123":
#                 for x5 in "123":
#                     for x6 in "123":
#                         for x7 in "123":
#                             res = x1+x2+x3+x4+x5+x6+x7
#                             s = 3
#                             for x in res:
#                                 if x == "1": s+=1
#                                 if x == "2": s+=4
#                                 if x == "3": s*=2
#                             if s == 27:
#                                 count_+=1
#
# print(count_)

#N13 = 21
# count_= 0
# for x1 in "123":
#     for x2 in "123":
#         for x3 in "123":
#             for x4 in "123":
#                 for x5 in "123":
#                     for x6 in "123":
#                         for x7 in "123":
#                             for x8 in "123":
#                                 res = x1+x2+x3+x4+x5+x6+x7+x8
#                                 s = 1
#                                 for x in res:
#                                     if x == "1": s+=1
#                                     if x == "2": s*=2
#                                     if x == "3": s*=3
#                                 if s == 34:
#                                     count_+=1
# print(count_)

#N14 = 53
# count_= 0
# for x1 in "123":
#     for x2 in "123":
#         for x3 in "123":
#             for x4 in "123":
#                 for x5 in "123":
#                     for x6 in "123":
#                         for x7 in "123":
#                             res = x1+x2+x3+x4+x5+x6+x7
#                             s = 2
#                             for x in res:
#                                 if x == "1": s+=1
#                                 if x == "2": s+=3
#                                 if x == "3": s*=2
#                             if s == 25:
#                                 count_+=1
# print(count_)

# N17 = 83
# arr = []
# for x1 in "123":
#     for x2 in "123":
#         for x3 in "123":
#             for x4 in "123":
#                 for x5 in "123":
#                     res = x1+x2+x3+x4+x5
#                     s = 10
#                     for x in res:
#                         if x == "1": s+=2
#                         if x == "2": s+=3
#                         if x == "3": s*=2
#                     arr.append(s)
# print(len(set(arr)))

# #N18 = 43
# def F(s,n):
#     if s == n: return 1
#     if s>n: return 0
#     return F(s+2,n)+F(s+3,n)+F(s*4,n)
# print(F(1,int("100",4)))

def F(s,n):
    if s ==n: return 1
    if s<n: return 0
    return F(s-2,n)+F(s - int(str(s)[len(str(s))-1]), n)
print(F(int("212",3),int("10",3)))



#N21 = 11

# arr = []
# for x1 in "123":
#     for x2 in "123":
#         for x3 in "123":
#             for x4 in "123":
#                 for x5 in "123":
#                     for x6 in "123":
#                         res = x1+x2+x3+x4+x5+x6
#                         s = 1
#                         for x in res:
#                             if x == "1":s+=1
#                             if x == "2": s+=2
#                             if x =="3":s*=2
#                         if s>=34 and s <=59:
#                             arr.append(s)
# print(len(set(arr)))