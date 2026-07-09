import tkinter as tk
from tkinter import messagebox

import pandas as pd 
import matplotlib.pyplot as plt 
from statsmodels.tsa.arima.model import ARIMA 
def predict():
    try:
        df = pd.read_csv("Reliance.csv")
        print(df.head())

        df["Date"] = pd.to_datetime(df["Date"])

        df = df.sort_values("Date")

        data = df["High"]
        days = int(days_entry.get())

        model = ARIMA(data, order=(6,1,0))
        model_fit = model.fit()
        forecast = model_fit.forecast(steps=days)

       
        result = ""
        for i in range(days):
            result += f"Days{i+1}: {forecast.iloc[i]:2f}\n"

        output.config(text=result)
    except Exception as e:
        messagebox.showerror("Error",str(e))

root = tk.Tk()
root.title("Stock Price Prediction")
root.geometry("500x350")

title = tk.Label(
    root,
    text="Stock Price Forecasting using ARIMA",
    font=("Arial", 16, "bold")
)
title.pack(pady=20)

tk.Label(root, text="Enter number of days:").pack()

days_entry = tk.Entry(root)
days_entry.pack()

btn = tk.Button(
    root,
    text="New Prediction Days",
    font=("Arial",12),
    command=predict
)
btn.pack(pady=10)

output = tk.Label(root, text="", font=("Arial",12), justify="left")
output.pack(pady=20)

root.mainloop()