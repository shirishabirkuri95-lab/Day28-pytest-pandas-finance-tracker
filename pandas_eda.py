import pandas as pd, json, time
start=time.time()
with open("config.json") as f: config=json.load(f)
try:
    df=pd.read_csv(config["input_file"])
except FileNotFoundError:
    print("Run generate_data.py first"); exit()
print(f"Original shape: {df.shape}")
print("Null values:\n", df.isnull().sum())
# Clean messy data
df=df.dropna(subset=["amount","category"])
df=df[df["amount"]>0]
df=df.drop_duplicates()
print(f"Cleaned shape: {df.shape}")
# Group analytics
print("\nCategory wise total:")
print(df.groupby("category")["amount"].agg(["sum","mean","count"]))
print("\nType wise total:")
print(df.groupby("type")["amount"].sum())
print("\nTop 5 users:")
print(df.groupby("user_id")["amount"].sum().sort_values(ascending=False).head())
df.to_csv(config["cleaned_file"],index=False)
print(f"\nEDA completed in {time.time()-start:.2f}s")
