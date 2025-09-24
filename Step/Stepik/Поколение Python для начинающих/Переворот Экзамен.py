n = input()
s = n[n.find("h") + 1:n.rfind("h")]
k = s[::-1]
n = n.replace(s, k)
print(n)




j = input()
print(j[:j.find('h')] + j[j.rfind('h'):j.find('h'):-1] + j[j.rfind('h'):])