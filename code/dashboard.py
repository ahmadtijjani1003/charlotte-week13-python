
import argparse
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns


def summarise_stores(df):
    required = {'date', 'store', 'region', 'visitors', 'orders', 'revenue_usd'}
    missing = required.difference(df.columns)

    if missing:
        raise ValueError('Missing columns: ' + ', '.join(sorted(missing)))

    if df.empty:
        return pd.DataFrame(columns=['store', 'revenue_usd', 'orders'])

    return df.groupby('store', as_index=False)[['revenue_usd', 'orders']].sum()

def make_dashboard(input_path, out_dir, context='retail'):
    df = pd.read_csv(input_path)
    df['date'] = pd.to_datetime(df['date'], errors='raise')
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    fig, axs = plt.subplots(2, 2, figsize=(12, 8), layout='constrained')

    if context == 'retail':

        summary = summarise_stores(df)
        daily = df.groupby('date', as_index=False)[['revenue_usd', 'orders']].sum()
        sns.lineplot(data=daily, x='date', y='revenue_usd', ax=axs[0, 0])
        axs[0, 0].set_title('Daily revenue')
        axs[0, 0].set_ylabel('USD')
        sns.barplot(data=summary, x='store', y='revenue_usd', ax=axs[0, 1], color='#287c85')
        axs[0, 1].set_title('Total revenue by store')
        axs[0, 1].set_ylabel('USD')
        sns.histplot(data=df, x='orders', bins=20, ax=axs[1, 0])

        axs[1, 0].set_title('Daily Orders Performance')
        axs[1, 0].set_xlabel('Number of Orders')
        axs[1, 0].set_ylabel('Number of Days')
        sns.scatterplot(data=df, x='visitors', y='orders', hue='region', ax=axs[1, 1])
        axs[1, 1].set_title('Visitors vs orders (association)')

    elif context == 'industrial':

        required = {'date', 'asset_id', 'pressure_psi', 'production_bbl', 'downtime_flag'}

        if not required.issubset(df.columns):
            raise ValueError('Missing industrial columns')

        sns.lineplot(data=df, x='date', y='production_bbl', hue='asset_id', ax=axs[0, 0])
        axs[0, 0].set_title('Simulated production decline')
        axs[0, 0].set_ylabel('Barrels/day')

        sns.lineplot(data=df, x='date', y='pressure_psi', hue='asset_id', ax=axs[0, 1])
        axs[0, 1].set_title('Simulated pressure drawdown')
        axs[0, 1].set_ylabel('psi')
        if (df['pressure_psi'] <= 0).any():
            raise ValueError('Log pressure plot requires positive psi')

        axs[0, 1].set_yscale('log')

        sns.histplot(data=df, x='production_bbl', ax=axs[1, 0], color='#287c85')
        axs[1, 0].set_title('Daily production distribution')

        sns.heatmap(
            df[['pressure_psi', 'production_bbl', 'downtime_flag']].corr(),
            annot=True,
            vmin=-1,
            vmax=1,
            cmap='coolwarm',
            ax=axs[1, 1]
        )
        axs[1, 1].set_title('Correlations, not causation')

    else:
        raise ValueError('context must be retail or industrial')
    for ax in axs[0, :]:
        ax.tick_params(axis='x', labelrotation=25)
    fig.suptitle(
        'SYNTHETIC INSTRUCTIONAL DATA — NOT REAL OPERATIONS',
        fontweight='bold',
        fontsize=12
    )

    png = out_dir / f'{context}_dashboard.png'
    pdf = out_dir / f'{context}_dashboard.pdf'

    fig.savefig(png, dpi=150, bbox_inches='tight')
    fig.savefig(pdf, bbox_inches='tight')

    plt.close(fig)

    return png, pdf

if __name__ == '__main__':

    ap = argparse.ArgumentParser()

    ap.add_argument('--input', required=True)
    ap.add_argument('--out', default='outputs')
    ap.add_argument('--context', choices=['retail', 'industrial'], default='retail')

    a = ap.parse_args()

    print('Generated:', *[str(p) for p in make_dashboard(a.input, a.out, a.context)])
