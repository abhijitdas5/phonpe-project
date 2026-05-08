from scripts.data_extraction import load_data
from scripts.data_transform import insert_data

df = load_data("data/")

print(df.head())

insert_data(df)