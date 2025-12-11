import pandas as pd
df = pd.read_csv("books_output.csv")
mapping = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
df["rating"]=df["rating"].map(mapping)
df["price"]=df["price"].str.replace('£','').astype(float)
df.columns = df.columns.str.strip()
df["name"]=df["name"].str.strip()       
df.drop_duplicates(inplace=True)    
print(df.isnull().sum())

df.to_csv("Cleaned_Book.csv",index=False)