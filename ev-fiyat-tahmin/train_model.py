import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split


def main():
    df = pd.read_csv("veriseti.csv")
    X = df[["metrekare"]].values
    y = df["fiyat"].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"Katsayi (w): {model.coef_[0]:,.2f} TL/m2")
    print(f"Sabit (b)  : {model.intercept_:,.2f} TL")
    print(f"Test MAE   : {mae:,.0f} TL")
    print(f"Test R2    : {r2:.4f}")

    joblib.dump(model, "model.joblib")
    print("Model kaydedildi: model.joblib")


if __name__ == "__main__":
    main()