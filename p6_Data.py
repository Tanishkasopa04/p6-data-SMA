import pandas as pd

df=pd.DataFrame({
    "post": ["good", "bad", "good", None],
    "likes": ["10", "5", "10", "15"]
})

print(df.info())

df=df.drop_duplicates()
df["post"]=df["post"].fillna("unknown")
df["likes"]=pd.to_numeric(df["likes"], errors="coerce")
df["likes"]=df["likes"].fillna(0)

df.to_csv("processed_social_data.csv", index=False)

print(df)
print("processed file saved")

# pip install pandas
# python p6_Data.py