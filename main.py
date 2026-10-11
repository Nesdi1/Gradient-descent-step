import pandas as pd
df= pd.read_csv("farmers.csv")
W=0.0
LR=0.01
for i, row in df.iterrows():
    X= row["cows"]
    real = row["subsidy_real"]
    a = W * X
    miss = a - real
    G = 2*miss*X
    W = W-(LR*G)
    print(f"Шаг{i}: вес W обновился до {W:.2f}")
print("\nФинальный вес после всех данных:", W)