#handle duplicates


df[["country", "gender"]].duplicated()

df2 = df.copy()

df.drop_duplicates(inplace=True)
