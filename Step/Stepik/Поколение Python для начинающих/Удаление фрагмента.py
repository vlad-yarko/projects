a = input()
print(a[:a.find("h")] + a[a.rfind("h") + 1:])

s = input()
h1 = s.find('h')
h2 = s.rfind('h')
x = s[h1:h2+1]
print(s.replace(x, ''))
