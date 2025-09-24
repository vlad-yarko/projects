n = input()

while n.find("[") != -1:
    unicode = n[n.find("[") + 3:n.find("]")]
    n = n.replace(n[n.find("["):n.find("]") + 1], str(chr(int(unicode))))

print(n)
