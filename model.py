import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load data
df = pd.read_csv("Mumbai House Prices.csv")

print("Total rows before cleaning:", len(df))

# 🔹 Convert price
def convert_price(row):
    try:
        price = float(row['price'])
        unit = str(row['price_unit']).lower().strip()

        if unit == 'cr':
            return price * 100
        elif unit == 'l':
            return price
        else:
            return None
    except:
        return None

df['price'] = df.apply(convert_price, axis=1)

# 🔹 Clean area
df['area'] = pd.to_numeric(df['area'], errors='coerce')

# 🔹 Keep required columns
df = df[['area', 'bhk', 'region', 'price']]

# 🔹 Drop missing
df = df.dropna(subset=['area', 'bhk', 'region', 'price'])

print("Rows after cleaning:", len(df))

# 🔹 Handle rare regions (IMPORTANT)
threshold = 10
region_counts = df['region'].value_counts()
valid_regions = region_counts[region_counts >= threshold].index

df['region'] = df['region'].apply(
    lambda x: x if x in valid_regions else 'other'
)

# 🔹 One-Hot Encoding
df = pd.get_dummies(df, columns=['region'])

# 🔹 Features & target
X = df.drop('price', axis=1)
y = df['price']

# 🔹 Train model
model = LinearRegression()
model.fit(X, y)

# 🔹 Save model + columns (FIXED)
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(list(X.columns), open("columns.pkl", "wb"))  # ✅ FIX

print("Model trained with region & saved!")