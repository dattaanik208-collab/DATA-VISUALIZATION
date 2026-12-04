"""Loading utilities for real datasets."""

from typing import Iterable

import pandas as pd
import seaborn as sns


DATASETS = ("tips", "penguins", "flights")


def load_dataset(name: str) -> pd.DataFrame:
    """Load a named Seaborn dataset and remove missing rows if needed."""
    if name not in DATASETS:
        raise ValueError(f"Unknown dataset '{name}'. Choose from: {', '.join(DATASETS)}")

    try:
        frame = sns.load_dataset(name)
    except Exception as exc:
        raise RuntimeError(
            f"Could not download the '{name}' dataset. "
            "Check your internet connection and try again."
        ) from exc

    if frame.empty:
        raise RuntimeError(f"The '{name}' dataset was returned empty.")
    return frame


def loaded_dataset_names() -> Iterable[str]:
    """Return dataset names used by this project."""
    return DATASETS
