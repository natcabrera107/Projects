from src.fetch import fetch_data
import pandas as pd
import matplotlib.pyplot as plt

if __name__ == "__main__":
    # Job openings
    raw_jol = fetch_data(
        endpoint="series/observations",
        params={"series_id": "JTSJOL", "observation_start": "2021-01-01"},
        save_as="job_openings.json"
    )
    df_jol = pd.DataFrame(raw_jol["observations"])
    df_jol["date"] = pd.to_datetime(df_jol["date"])
    df_jol["value"] = pd.to_numeric(df_jol["value"], errors="coerce")

    # Unemployment rate
    raw_unrate = fetch_data(
        endpoint="series/observations",
        params={"series_id": "UNRATE", "observation_start": "2021-01-01"},
        save_as="unrate.json"
    )
    df_unrate = pd.DataFrame(raw_unrate["observations"])
    df_unrate["date"] = pd.to_datetime(df_unrate["date"])
    df_unrate["value"] = pd.to_numeric(df_unrate["value"], errors="coerce")

    # CPI
    raw_cpi = fetch_data(
        endpoint="series/observations",
        params={"series_id": "CPIAUCSL", "observation_start": "2021-01-01"},
        save_as="cpi.json"
    )
    df_cpi = pd.DataFrame(raw_cpi["observations"])
    df_cpi["date"] = pd.to_datetime(df_cpi["date"])
    df_cpi["value"] = pd.to_numeric(df_cpi["value"], errors="coerce")

    # Plot all three stacked
    fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)

    axes[0].plot(df_jol["date"], df_jol["value"], color="tab:blue")
    axes[0].set_title("Job Openings (Thousands)")

    axes[1].plot(df_unrate["date"], df_unrate["value"], color="tab:red")
    axes[1].set_title("Unemployment Rate (%)")

    axes[2].plot(df_cpi["date"], df_cpi["value"], color="tab:green")
    axes[2].set_title("CPI (Cost of Goods Index)")
    axes[2].set_xlabel("Date")

    plt.tight_layout()
    plt.savefig("data/processed/labor_chart.png")
    plt.show()

    corr_matric = 