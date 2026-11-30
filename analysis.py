from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = Path(__file__).parent / "data" / "web_traffic.csv"
OUTPUT_DIR = Path(__file__).parent / "outputs"


def load_data():
    df = pd.read_csv(DATA_PATH, parse_dates=["timestamp"])
    required = {
        "session_id", "user_id", "timestamp", "page", "event_type",
        "duration_seconds", "source", "device", "converted"
    }
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df


def calculate_metrics(df):
    page_views = int((df["event_type"] == "page_view").sum())
    sessions = df.groupby("session_id")
    session_durations = sessions["duration_seconds"].sum()
    page_counts = sessions["page"].nunique()
    bounce_sessions = int((page_counts == 1).sum())
    converted_sessions = int(sessions["converted"].max().sum())

    return {
        "Page views": page_views,
        "Unique visitors": int(df["user_id"].nunique()),
        "Sessions": int(df["session_id"].nunique()),
        "Average session duration (sec)": round(float(session_durations.mean()), 1),
        "Bounce rate (%)": round(100 * bounce_sessions / max(len(sessions), 1), 1),
        "Conversion rate (%)": round(100 * converted_sessions / max(len(sessions), 1), 1),
    }


def main():
    df = load_data()
    OUTPUT_DIR.mkdir(exist_ok=True)

    print("\nWEB TRAFFIC SUMMARY")
    for name, value in calculate_metrics(df).items():
        print(f"{name}: {value}")

    page_views = df[df["event_type"] == "page_view"]["page"].value_counts()
    exits = df.sort_values("timestamp").groupby("session_id").tail(1)["page"].value_counts()
    source_sessions = df.groupby("source")["session_id"].nunique().sort_values(ascending=False)

    print("\nMost viewed pages:\n", page_views)
    print("\nMost common exit pages:\n", exits)
    print("\nSessions by source:\n", source_sessions)

    fig, ax = plt.subplots(figsize=(9, 5))
    page_views.sort_values().plot(kind="barh", ax=ax)
    ax.set_title("Page Views by Page")
    ax.set_xlabel("Page views")
    ax.set_ylabel("Page")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "page_views.png", dpi=150)
    plt.close(fig)

    print(f"\nChart saved to: {OUTPUT_DIR / 'page_views.png'}")


if __name__ == "__main__":
    main()
