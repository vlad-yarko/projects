import pandas as pd


data = [
    [1, 2, 3],
    ['hui', 'huii', 'huiii'],
    [4, 5, 6]
]

df = pd.DataFrame(data=data, columns=['name', 'age', 'city'], index=['a', 'b', 'c'])

print(df.index)