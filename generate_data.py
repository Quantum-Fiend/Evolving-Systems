import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def generate_covid_data():
    dates = pd.date_range(start="2020-01-01", end="2022-12-31")
    n = len(dates)
    # Simulate waves using Gaussian peaks
    x = np.linspace(0, 100, n)
    wave1 = 1000 * np.exp(-((x - 20)**2) / 10)
    wave2 = 2500 * np.exp(-((x - 50)**2) / 15)
    wave3 = 5000 * np.exp(-((x - 80)**2) / 12)
    noise = np.random.normal(0, 50, n).clip(min=0)
    cases = (wave1 + wave2 + wave3 + noise).astype(int)
    
    df = pd.DataFrame({"date": dates, "new_cases": cases})
    df["cumulative_cases"] = df["new_cases"].cumsum()
    df.to_csv("data/covid_data.csv", index=False)
    print("COVID data generated.")

def generate_weather_data():
    dates = pd.date_range(start="2010-01-01", end="2023-12-31")
    n = len(dates)
    # Trend + Seasonality + Noise
    trend = 0.0001 * np.arange(n) # Slow warming
    seasonality = 15 * np.sin(2 * np.pi * dates.dayofyear / 365.25)
    noise = np.random.normal(0, 3, n)
    temp = 20 + trend + seasonality + noise
    
    # Rainfall with zero-inflation
    rainfall = np.random.gamma(2, 2, n) * (np.random.rand(n) > 0.7)
    
    df = pd.DataFrame({"date": dates, "temperature": temp, "rainfall": rainfall})
    df.to_csv("data/weather_data.csv", index=False)
    print("Weather data generated.")

def generate_stock_data():
    dates = pd.date_range(start="2015-01-01", end="2023-12-31", freq='B')
    n = len(dates)
    # Geometric Brownian Motion
    so = 100
    mu = 0.0005
    sigma = 0.02
    returns = np.random.normal(mu, sigma, n)
    price = so * np.exp(np.cumsum(returns))
    
    df = pd.DataFrame({"date": dates, "close": price})
    df["returns"] = df["close"].pct_change()
    df.to_csv("data/stock_data.csv", index=False)
    print("Stock data generated.")

def generate_sports_data():
    # Simulate player performance over a decade
    dates = pd.date_range(start="2010-01-01", end="2023-12-31", freq='M')
    n = len(dates)
    # Aging curve: Quadratic peaking around middle of career
    ages = np.linspace(18, 35, n)
    performance_base = 100 - (ages - 27)**2 * 1.5
    noise = np.random.normal(0, 5, n)
    performance = (performance_base + noise).clip(min=0)
    
    df = pd.DataFrame({"month": dates, "age": ages, "performance_index": performance})
    df.to_csv("data/sports_data.csv", index=False)
    print("Sports data generated.")

if __name__ == "__main__":
    if not os.path.exists("data"):
        os.makedirs("data")
    generate_covid_data()
    generate_weather_data()
    generate_stock_data()
    generate_sports_data()
