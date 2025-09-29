a = int(input('довжина = '))
b = int(input('ширина = '))
c = int(input('висота = '))
d = int(input('довжина отвору = '))
e = int(input('ширина отвору = '))

if (a <= d and b <= e) or (a <= e and b <= d) or \
   (a <= d and c <= e) or (a <= e and c <= d) or \
   (b <= d and c <= e) or (b <= e and c <= d):
	print('Yes')
else:
	print('No')

