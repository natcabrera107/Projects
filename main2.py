from src.fetch import fetch_data
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

if __name__ == "__main__":
    # Job openings
    raw_jol = fetch_data(endpoint="series/observations",
        params={"series_id": "JTSJOL", "observation_start": "2021-01-01"},
        save_as="job_openings.json")
    df_jol = pd.DataFrame(raw_jol["observations"])[["date", "value"]]
    df_jol["date"] = pd.to_datetime(df_jol["date"])
    df_jol["value"] = pd.to_numeric(df_jol["value"], errors="coerce")
    df_jol = df_jol.rename(columns={"value": "job_openings"})

    # Unemployment rate
    raw_unrate = fetch_data(endpoint="series/observations",
        params={"series_id": "UNRATE", "observation_start": "2021-01-01"},
        save_as="unrate.json")
    df_unrate = pd.DataFrame(raw_unrate["observations"])[["date", "value"]]
    df_unrate["date"] = pd.to_datetime(df_unrate["date"])
    df_unrate["value"] = pd.to_numeric(df_unrate["value"], errors="coerce")
    df_unrate = df_unrate.rename(columns={"value": "unemployment_rate"})

    # CPI
    raw_cpi = fetch_data(endpoint="series/observations",
        params={"series_id": "CPIAUCSL", "observation_start": "2021-01-01"},
        save_as="cpi.json")
    df_cpi = pd.DataFrame(raw_cpi["observations"])[["date", "value"]]
    df_cpi["date"] = pd.to_datetime(df_cpi["date"])
    df_cpi["value"] = pd.to_numeric(df_cpi["value"], errors="coerce")
    df_cpi = df_cpi.rename(columns={"value": "cpi"})

    # merge all three on date
    merged = df_jol.merge(df_unrate, on="date").merge(df_cpi, on="date")

    # correlation matrix
    corr = merged[["job_openings", "unemployment_rate", "cpi"]].corr()
    print(corr)

    sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
    plt.title("Correlation Between Labor Market Indicators")
    plt.tight_layout()
    plt.savefig("data/processed/correlation_heatmap.png")
    plt.show()