"""Practice B (guided): operations CSV batches -> four-panel PNG/PDF.

Use Practice A as a model. Complete each TODO; instructor offers hints.
Do not make unsupported real-world NPT claims from these synthetic data.
"""
import argparse
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

REQUIRED={'date','well_id','pressure_psi','oil_rate_bpd','downtime_hours'}

def load_operations(input_dir: Path) -> pd.DataFrame:
    paths=sorted(input_dir.glob('*.csv'))
    if not paths:
        raise FileNotFoundError('No input CSV batches found')
    df=pd.concat([pd.read_csv(p) for p in paths],ignore_index=True)
    # TODO 1: test missing required columns and raise ValueError
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f'Missing required columns: {sorted(missing)}')
    # TODO 2: convert date to datetime; numeric measurements to numeric
    df['date'] = pd.to_datetime(df['date'])
    for col in ('pressure_psi','oil_rate_bpd','downtime_hours'):
        df[col] = pd.to_numeric(df[col], errors='raise')
    # TODO 3: sort by date and well_id
    df = df.sort_values(['date', 'well_id']).reset_index(drop=True)
    return df

def make_dashboard(df: pd.DataFrame, output_dir: Path):
    output_dir.mkdir(parents=True,exist_ok=True)
    fig, axes=plt.subplots(2,2,figsize=(12,8),layout='constrained')
    # TODO 4: lineplot date against oil_rate_bpd for each well_id in axes[0,0]
    sns.lineplot(
        data=df,
        x='date',
        y='oil_rate_bpd',
        hue='well_id',
        ax=axes[0, 0]
    )
    # TODO 5: lineplot date against pressure_psi for each well_id in axes[0,1]
    sns.lineplot(
        data=df,
        x='date',
        y='pressure_psi',
        hue='well_id',
        ax=axes[0, 1]
    )
    # TODO 6: barplot of total downtime_hours by well_id in axes[1,0]
    downtime_by_well = df.groupby('well_id')['downtime_hours'].sum()
    sns.barplot(x=downtime_by_well.index, y=downtime_by_well.values, ax=axes[1, 0])
    # TODO 7: heatmap of correlations among pressure_psi, oil_rate_bpd, downtime_hours in axes[1,1]
    sns.heatmap(df[['pressure_psi', 'oil_rate_bpd', 'downtime_hours']].corr(), vmin=-1, vmax=1, annot=True, fmt='.2f', ax=axes[1, 1])
    # TODO 8: axis labels/units, titles, and clear SYNTHETIC dashboard title
    axes[0, 0].set(title='Oil Rate by Well', xlabel='Date', ylabel='Oil Rate (bpd)')
    axes[0, 1].set(title='Pressure by Well', xlabel='Date', ylabel='Pressure (psi)')
    axes[1, 0].set(title='Total Downtime by Well', xlabel='Well ID', ylabel='Downtime (hours)')
    axes[1, 1].set_title('Correlation Matrix')
    # TODO 9: save to operations_dashboard.png and .pdf; close figure
    png = output_dir / 'operations_dashboard.png'
    pdf = output_dir / 'operations_dashboard.pdf'

    fig.savefig(png, dpi=150, bbox_inches='tight')
    fig.savefig(pdf, bbox_inches='tight')

    plt.close(fig)

    print('Saved:', png, pdf)

def main():
    p=argparse.ArgumentParser();p.add_argument('--input-dir',type=Path,required=True);p.add_argument('--output-dir',type=Path,required=True)
    a=p.parse_args();df=load_operations(a.input_dir);make_dashboard(df,a.output_dir)
if __name__=='__main__':main()
