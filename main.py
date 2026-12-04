"""Run the complete Matplotlib and Seaborn visualization project."""

from pathlib import Path

from src.data_loader import load_dataset
from src.visualizations import generate_all


def write_insights(output_dir: Path, tips, penguins) -> None:
    strongest = penguins.select_dtypes(include="number").corr().unstack()
    strongest = strongest[strongest.index.get_level_values(0) != strongest.index.get_level_values(1)]
    strongest = strongest.drop_duplicates().sort_values(ascending=False)
    strongest_pair = strongest.index[0]
    strongest_value = strongest.iloc[0]

    lines = [
        "DATA VISUALIZATION INSIGHTS",
        "",
        f"Tip records analyzed: {len(tips)}",
        f"Penguin records analyzed: {len(penguins)}",
        f"Highest penguin numeric correlation: "
        f"{strongest_pair[0]} vs {strongest_pair[1]} ({strongest_value:.2f})",
        f"Average restaurant bill: ${tips['total_bill'].mean():.2f}",
        f"Average tip: ${tips['tip'].mean():.2f}",
        "",
        "Story:",
        "The charts compare tipping patterns, body and bill measurements,",
        "distribution shapes, and relationships across real-world observations.",
    ]
    (output_dir / "insights.txt").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    tips = load_dataset("tips")
    penguins = load_dataset("penguins")
    flights = load_dataset("flights")

    chart_names = generate_all(tips, penguins, flights, output_dir)
    write_insights(output_dir, tips, penguins)

    print("Generated visualizations:")
    for name in chart_names:
        print(f"  - output/{name}.png")
        print(f"  - output/{name}.pdf")
    print("  - output/insights.txt")


if __name__ == "__main__":
    main()
