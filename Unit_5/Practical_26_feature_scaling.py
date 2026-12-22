# Name      : Divyansh Sahariya
# ERP ID    : RU-25-10485
# Unit      : 5 - Fundamentals of Machine Learning and AI Ethics
# Practical : 26 - Min-Max Scaling and Standardization

#   Min-Max scaling : x' = (x - min) / (max - min)    -> values from 0 to 1
#   Standardization : z  = (x - mean) / std           -> mean 0, std 1

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler


def main():
    df = pd.DataFrame({
        "Age": [19, 22, 25, 31, 38, 45, 52, 60],
        "Salary": [18000, 25000, 32000, 48000, 60000, 75000, 90000, 120000],
        "Experience": [0, 1, 2, 6, 12, 20, 27, 35],
    })
    print("Original data:")
    print(df.to_string())

    # by formula (ddof=0 because StandardScaler uses the population std)
    minmax = (df - df.min()) / (df.max() - df.min())
    standard = (df - df.mean()) / df.std(ddof=0)
    print("\nMin-Max scaled:")
    print(minmax.round(3).to_string())
    print("\nStandardized:")
    print(standard.round(3).to_string())

    print("\nSummary (min, max, mean, std):")
    for name, data in [("Original", df), ("Min-Max", minmax), ("Standardized", standard)]:
        print(f"  {name}")
        for c in data.columns:
            v = data[c]
            print(f"    {c:<11}{v.min():>11.2f}{v.max():>11.2f}{abs(v.mean().round(6)):>11.2f}{v.std(ddof=0):>11.2f}")

    print("\nSame result as scikit-learn:")
    print("  MinMaxScaler  :", bool(np.allclose(minmax, MinMaxScaler().fit_transform(df))))
    print("  StandardScaler:", bool(np.allclose(standard, StandardScaler().fit_transform(df))))

    # one very large value squeezes all the other Min-Max values close to 0
    salary = np.array([18000, 25000, 32000, 48000, 1000000])
    print("\nEffect of an outlier on Min-Max scaling:")
    print("  Salary :", salary.tolist())
    print("  Scaled :", ((salary - salary.min()) / (salary.max() - salary.min())).round(3).tolist())


if __name__ == "__main__":
    main()
