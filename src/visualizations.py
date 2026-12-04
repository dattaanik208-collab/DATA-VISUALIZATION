"""Chart creation and shared formatting helpers."""

from pathlib import Path
from typing import Iterable

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


CUSTOM_COLORS = [
    "#0B6E69",
    "#E76F51",
    "#457B9D",
    "#F4A261",
    "#7D6B91",
]

sns.set_theme(
    style="whitegrid",
    context="notebook",
    palette=CUSTOM_COLORS,
)
plt.rcParams.update(
    {
        "figure.dpi": 120,
        "savefig.dpi": 300,
        "axes.titleweight": "bold",
        "axes.labelweight": "semibold",
        "axes.edgecolor": "#4A5568",
        "grid.alpha": 0.25,
        "font.family": "DejaVu Sans",
    }
)


def save_figure(fig: plt.Figure, output_dir: Path, basename: str) -> None:
    """Save a publication-quality PNG and PDF."""
    output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_dir / f"{basename}.png", bbox_inches="tight")
    fig.savefig(output_dir / f"{basename}.pdf", bbox_inches="tight")


def create_bar_chart(tips: pd.DataFrame, output_dir: Path) -> None:
    summary = (
        tips.groupby("day", observed=True)["tip"]
        .mean()
        .sort_index()
        .reset_index(name="Average tip")
    )

    fig, ax = plt.subplots(figsize=(9, 6))
    bars = ax.bar(
        summary["day"],
        summary["Average tip"],
        color=CUSTOM_COLORS[0],
        edgecolor="#064943",
        linewidth=1,
    )
    ax.bar_label(bars, fmt="$%.2f", padding=5)
    ax.set(
        title="Average Restaurant Tip by Day",
        xlabel="Day of Week",
        ylabel="Average Tip (USD)",
        ylim=(0, summary["Average tip"].max() * 1.25),
    )
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    save_figure(fig, output_dir, "01_bar_chart_tips_by_day")
    plt.close(fig)


def create_scatter_plot(penguins: pd.DataFrame, output_dir: Path) -> None:
    species_order = penguins["species"].dropna().unique()
    palette = dict(zip(species_order, CUSTOM_COLORS[: len(species_order)]))

    fig, ax = plt.subplots(figsize=(9, 6))
    sns.scatterplot(
        data=penguins,
        x="bill_length_mm",
        y="bill_depth_mm",
        hue="species",
        palette=palette,
        s=80,
        alpha=0.82,
        edgecolor="white",
        linewidth=0.5,
        ax=ax,
    )
    ax.set(
        title="Penguin Bill Measurements by Species",
        xlabel="Bill Length (mm)",
        ylabel="Bill Depth (mm)",
    )
    ax.legend(title="Species", frameon=False)
    sns.despine(ax=ax)
    save_figure(fig, output_dir, "02_scatter_penguin_measurements")
    plt.close(fig)


def create_histogram(tips: pd.DataFrame, output_dir: Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.histplot(
        data=tips,
        x="total_bill",
        bins=18,
        kde=True,
        color=CUSTOM_COLORS[1],
        edgecolor="white",
        ax=ax,
    )
    ax.axvline(
        tips["total_bill"].mean(),
        color=CUSTOM_COLORS[0],
        linestyle="--",
        linewidth=2,
        label=f"Mean: ${tips['total_bill'].mean():.2f}",
    )
    ax.set(
        title="Distribution of Restaurant Total Bills",
        xlabel="Total Bill (USD)",
        ylabel="Number of Bills",
    )
    ax.legend(frameon=False)
    sns.despine(ax=ax)
    save_figure(fig, output_dir, "03_histogram_total_bills")
    plt.close(fig)


def create_box_plot(penguins: pd.DataFrame, output_dir: Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.boxplot(
        data=penguins,
        x="species",
        y="flipper_length_mm",
        hue="species",
        palette=CUSTOM_COLORS[: penguins["species"].nunique()],
        legend=False,
        width=0.62,
        linecolor="#2D3748",
        linewidth=1.4,
        ax=ax,
    )
    ax.set(
        title="Flipper Length Distribution by Penguin Species",
        xlabel="Species",
        ylabel="Flipper Length (mm)",
    )
    sns.despine(ax=ax)
    save_figure(fig, output_dir, "04_boxplot_flipper_length")
    plt.close(fig)


def create_correlation_heatmap(penguins: pd.DataFrame, output_dir: Path) -> None:
    numeric = penguins.select_dtypes(include="number").dropna()
    correlation = numeric.corr()

    fig, ax = plt.subplots(figsize=(9, 7))
    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="crest",
        vmin=-1,
        vmax=1,
        center=0,
        square=True,
        linewidths=1,
        linecolor="#FFFFFF",
        cbar_kws={"label": "Correlation coefficient", "shrink": 0.82},
        ax=ax,
    )
    ax.set_title("Correlation Matrix: Penguin Measurements", pad=16)
    ax.set_xlabel("")
    ax.set_ylabel("")
    save_figure(fig, output_dir, "05_correlation_heatmap_penguins")
    plt.close(fig)


def create_flights_heatmap(flights: pd.DataFrame, output_dir: Path) -> None:
    """Show how monthly airline passenger counts change by year."""
    monthly = flights.pivot(index="month", columns="year", values="passengers")
    month_order = [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
    ]
    monthly = monthly.reindex(month_order)

    fig, ax = plt.subplots(figsize=(13, 7))
    sns.heatmap(
        monthly,
        cmap="mako",
        linewidths=0.35,
        linecolor="white",
        cbar_kws={"label": "Passengers (thousands)"},
        ax=ax,
    )
    ax.set(
        title="Monthly Airline Passengers by Year",
        xlabel="Year",
        ylabel="Month",
    )
    ax.tick_params(axis="x", rotation=45)
    save_figure(fig, output_dir, "06_heatmap_airline_passengers")
    plt.close(fig)


def generate_all(
    tips: pd.DataFrame,
    penguins: pd.DataFrame,
    flights: pd.DataFrame,
    output_dir: Path,
) -> list[str]:
    """Generate every required chart and return their basenames."""
    charts: Iterable[str] = (
        "01_bar_chart_tips_by_day",
        "02_scatter_penguin_measurements",
        "03_histogram_total_bills",
        "04_boxplot_flipper_length",
        "05_correlation_heatmap_penguins",
        "06_heatmap_airline_passengers",
    )
    create_bar_chart(tips, output_dir)
    create_scatter_plot(penguins, output_dir)
    create_histogram(tips, output_dir)
    create_box_plot(penguins, output_dir)
    create_correlation_heatmap(penguins, output_dir)
    create_flights_heatmap(flights, output_dir)
    return list(charts)
