from statistics import mode
from typing import Dict, List

import numpy as np


def get_statistical_param(parameter: str, dataset: List[float]) -> float | None:
    if (len(dataset)) == 0:
        return None
    valid_params = (
        "mean",
        "mode",
        "median",
        "range",
        "standard_deviation",
        "variance",
        "statistical_summary",
    )
    normalized_parameter: str = parameter.strip().casefold()
    if normalized_parameter not in valid_params:
        return None
    elif normalized_parameter == "mean":
        return get_mean(dataset)
    elif normalized_parameter == "mode":
        return get_mode(dataset)
    elif normalized_parameter == "median":
        return get_median(dataset)
    elif normalized_parameter == "range":
        return get_range(dataset)
    elif normalized_parameter == "variance":
        return get_variance(dataset)
    elif normalized_parameter == "standard_deviation":
        return get_std_dev(dataset)
    else:
        return get_summary(dataset)


def get_range(dataset: List[float]) -> None | float:
    np_array = np.array(dataset)
    return None if len(dataset) == 0 else round(np_array.max() - np_array.min(), 4)


def get_mean(dataset: List[float]) -> None | float:
    return None if len(dataset) == 0 else round(np.array(dataset).mean(), 4)


def get_mode(dataset: List[float]) -> None | float:
    return None if (len(dataset)) == 0 else mode(dataset)


def get_median(dataset: List[float]) -> None | float:
    return None if len(dataset) == 0 else np.median(np.array(dataset))


def get_variance(dataset: List[float]) -> None | float:
    return None if len(dataset) == 0 else round(np.var(np.array(dataset)), 4)


def get_std_dev(dataset: List[float]) -> None | float:
    return None if len(dataset) == 0 else round(np.array(dataset).std(), 4)


def get_summary(dataset: List[float]) -> None | Dict[str, float | None]:
    if (len(dataset)) == 0:
        return None
    return {
        "data_points": len(dataset),
        "range": get_range(dataset),
        "mean": get_mean(dataset),
        "mode": get_mode(dataset),
        "median": get_median(dataset),
        "variance": get_variance(dataset),
        "standard_deviation": get_std_dev(dataset),
    }
