## Week 13 Class 5 \- Chart findings

Student: Safwan Kari

Repository PR URL: https://github.com/safwankari-prog/Charlotte-week13-python-/pull/1

Dataset: synthetic\_well\_daily.csv (fictional data \- not actual wells)

### Observation 1

**Chart:** Oil Rate Trend

WELL\-NORTH shows an overall decline in oil production from approximately **799 bpd** on 2026\-09\-01 to about **578 bpd** on 2026\-10\-12. WELL\-SOUTH also declines overall from approximately **580 bpd** on 2026\-09\-01 to about **426 bpd** on 2026\-10\-12. Production varies day to day, but the general trend for both wells is downward over the period shown.

### Observation 2

**Chart:** Pressure Trend (log scale)

Pressure measurements decrease over time for both wells. WELL\-NORTH declines from approximately **3299 psi** at the beginning of September to about **2971 psi** by 2026\-10\-12. WELL\-SOUTH declines from approximately **2899 psi** to about **2545 psi** over the same period. A small number of pressure readings are missing and therefore do not appear in the chart.

### Limitation

This dataset is synthetic and represents fictional well operations. The charts show patterns in the provided data but cannot prove the causes of production declines, pressure changes, or downtime events. The downtime values are simulated hours and should not be interpreted as validated Non\-Productive Time (NPT) classifications or operational failure records.

### Explain my code

I completed the load\_and\_clean() and make\_dashboard() functions.

One validation step was checking that all required columns were present before analysis and raising an error if any were missing. I also converted dates and numeric measurements into appropriate data types for accurate plotting and calculations.

One plotting choice was using a logarithmic y\-axis for the pressure chart. This makes it easier to compare pressure trends across wells while preserving differences in magnitude. I also used separate subplots so production, pressure, downtime, and correlations could be viewed together on a single dashboard.

### Reproduce

Command run:

python assessment\_starter.py \-\-input ../data/synthetic\_well\_daily.csv \-\-output\-dir ../outputs/assessment\_starter

Output files created:

- well\_health\_dashboard.png
- well\_health\_dashboard.pdf

### Support and AI disclosure

Consulted course notes, Python documentation for pandas, matplotlib, and seaborn, and used Microsoft Copilot for debugging assistance and explanation of command\-line errors. All submitted code was reviewed and understood before use.

