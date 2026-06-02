#---------------------------------------------------------------------------------------
# Name:        module1
# Purpose:
#
# Author:      PC
#
# Created:     01-06-2026
# Copyright:   (c) PC 2026
# Licence:     <your licence>
#---------------------------------------------------------------------------------------

def main():
    pass

if __name__ == '__main__':
    main()
numbers = []
for idx in range(9):
    val = int(input(f"enter {idx + 1}th term of your matrix: "))
    numbers.append(val)

a, b, c, d, e, f, g, h, i = numbers

det1 = a * ((e*i)-(f*h))

det2 = b * ((d*i)-(f*g))

det3 = c * ((d*h)-(e*g))

det = det1 - det2 + det3

a1 = (e*i)-(f*h)
b1 = -(d*i)-(f*g)
c1 = (d*h)-(e*g)
d1 = -(b*i)-(c*h)
e1 = (a*i)-(g*c)
f1 = -(a*h)-(b*g)
g1 = (b*f)-(c*e)
h1 = -(a*f)-(d*c)
i1 = (e*a)-(d*b)

j = a1/det
k = b1/det
l = c1/det
m = d1/det
n = e1/det
o = f1/det
p = g1/det
q = h1/det
r = i1/det

'''
a d g
b e h
c f i
'''

matrix_c = [a1,b1,c1,d1,e1,f1,g1,h1,i1]

matrix_d = [j,m,p,k,n,q,l,o,r]

labels = ["cofactor matrix is", "inverse matrix is"]

if det == 0:
    print("there exists no inverse")

else:
    print("determinant is", det)

for label, matrix in zip(labels, (matrix_c, matrix_d)):
    print(label)
    print(matrix, sep="/n", end="       ")



