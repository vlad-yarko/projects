from re import search

a = "afdfdDFDFsdsf93rx$HHOHFO$EF0$4T0UOHOfadsdaLJK$9879HKJ"

b = search(r"\$[A-Z\d]+", a).group()
print(b)

