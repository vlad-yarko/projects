import twint

# Налаштування
c = twint.Config()
c.Username = "Vova22646111707"
c.Limit = 1  # Ліміт на кількість твітів
c.Pandas = True

# Отримання твітів
twint.run.Search(c)

# Виведення останнього твітту
df = twint.storage.panda.Tweets_df
print(df.iloc[0]['tweet'])
