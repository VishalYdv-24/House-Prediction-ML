import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

df = pd.read_csv(r"D:\path\to\house-price.csv")


x = df[['area']]
y = df['price']

model = LinearRegression()
model.fit(x,y)

pickle.dump(model,open('model.pkl',"wb"))

print("Model trained using CSV & saved!")