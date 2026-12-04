# Data Visualization with Matplotlib & Seaborn

A complete Python project that turns real datasets into clear, compelling visual stories.

## Requirements covered

- Bar charts and scatter plots
- Histogram and box plot generation
- Correlation heatmap generation
- Custom color palettes and plot formatting

## Project structure

```text
Data Visualization/
|-- main.py
|-- src/
|   |-- data_loader.py
|   `-- visualizations.py
|-- output/
|-- requirements.txt
`-- README.md
```

The project uses public datasets distributed with Seaborn:

- `tips`: restaurant bill and tip information
- `penguins`: penguin species measurements
- `flights`: monthly airline passenger counts

## Setup

```powershell
cd "D:\Data Visualization"
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```powershell
python main.py
```

The program creates publication-style PNG and PDF graphics in `output/`, plus a concise summary in `output/insights.txt`.

## Charts

- `01_bar_chart_tips_by_day.png/pdf`: average tips for each restaurant day
- `02_scatter_penguin_measurements.png/pdf`: bill length versus bill depth, grouped by species
- `03_histogram_total_bills.png/pdf`: distribution of restaurant bill totals
- `04_boxplot_flipper_length.png/pdf`: flipper-length distribution by penguin species
- `05_correlation_heatmap_penguins.png/pdf`: correlations among numeric penguin measurements
- `06_heatmap_airline_passengers.png/pdf`: monthly passenger counts by year

All charts use a reusable custom palette and consistent labels, titles, legends, and grid formatting.
