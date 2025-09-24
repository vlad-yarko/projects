def l(list):
        r = True
        k = []
        for i in list:
                if i == "flick":
                        r = not r
                k.append(r)
        return k

n = input(": ")
p = n.split()

print(l(p))