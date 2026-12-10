"""Practice C (25 min, independent).
No AI-generated answers, peer coding, or mentor code. Notes/docs allowed.
Complete save_daily_trend() ONLY; the supplied CLI helps test your function.
"""
from pathlib import Path
import argparse
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def save_daily_trend(df: pd.DataFrame, value_column: str, output_file: Path) -> Path:
    """Save one line chart showing DAILY SUM of value_column across all rows.

    Requirements:
    (1) Require nonempty df with columns 'date' and value_column; otherwise raise ValueError.
    (2) Parse dates and coerce numbers; reject invalid numeric values via ValueError.
    (3) Group by date, sum value_column, and sort dates ascending.
    (4) Draw a labelled time-series line plot with title and units in ylabel if known.
    (5) Create output parent directory, save PNG, close figure and return output_file.
    Do not mutate the caller's df. Do not use pre-written solutions.
    """
    # YOUR CODE BELOW (replace this placeholder):
    if not isinstance(df, pd.DataFrame):
        raise ValueError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame cannot be empty.")
    required_columns = ["date", value_column]
    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        raise ValueError(
            f"Required column(s) missing: {missing_columns}. "
            f"Available columns: {list(df.columns)}"
        )
    data = df[required_columns].copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    if data["date"].isna().any():
        raise ValueError("Invalid or missing date values found.")
    data[value_column] = pd.to_numeric(
        data[value_column], errors="coerce"
    )

    if data[value_column].isna().any():
        raise ValueError("Invalid or missing numeric values found.")
    daily_totals = (
        data.groupby("date")[value_column]
        .sum()
        .sort_index()
    )
    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(
        daily_totals.index,
        daily_totals.values,
        marker="o",
        linestyle="-",
        label=f"Daily {value_column}"
    )
    ax.set_title(f"Daily {value_column.replace('_', ' ').title()} Trend")
    ax.set_xlabel("Date")
    units = {
        "revenue_usd": "Revenue (USD)",
        "revenue": "Revenue",
        "sales": "Sales",
        "production": "Production"
    }
    ax.set_ylabel(units.get(value_column, value_column.replace("_", " ").title()))
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout()
    try:
        fig.savefig(output_file, format="png", dpi=300, bbox_inches="tight")
    finally:
        plt.close(fig)
    return output_file




def main():
    p=argparse.ArgumentParser();p.add_argument('--input-dir',type=Path,required=True);p.add_argument('--output-dir',type=Path,required=True)
    a=p.parse_args(); files=sorted(a.input_dir.glob('*.csv'))
    if not files:raise FileNotFoundError('No CSV batches')
    df=pd.concat([pd.read_csv(p) for p in files],ignore_index=True)
    outfile=save_daily_trend(df,'revenue_usd',a.output_dir/'daily_revenue.png')
    print('Saved:',outfile)
if __name__=='__main__':main()
