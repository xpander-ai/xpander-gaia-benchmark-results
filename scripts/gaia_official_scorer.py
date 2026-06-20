"""Faithful port of the official GAIA leaderboard scorer.

Mirrors https://huggingface.co/spaces/gaia-benchmark/leaderboard/blob/main/scorer.py
as of fetch on 2026-05-12. Behavior must stay identical for benchmark-comparability;
do not "improve" semantics here.
"""
import re
import string
import warnings
from typing import Any, List


def normalize_number_str(number_str: str) -> float:
    for char in ["$", "%", ","]:
        number_str = number_str.replace(char, "")
    try:
        return float(number_str)
    except ValueError:
        return float("inf")


def split_string(s: str, char_list: List[str] = [",", ";"]) -> List[str]:
    pattern = f"[{''.join(char_list)}]"
    return re.split(pattern, s)


def normalize_str(input_str: str, remove_punct: bool = True) -> str:
    no_spaces = re.sub(r"\s", "", input_str)
    if remove_punct:
        translator = str.maketrans("", "", string.punctuation)
        return no_spaces.lower().translate(translator)
    return no_spaces.lower()


def is_float(element: Any) -> bool:
    try:
        float(element)
        return True
    except (ValueError, TypeError):
        return False


def question_scorer(model_answer: Any, ground_truth: Any) -> bool:
    if model_answer is None:
        model_answer = "None"
    model_answer = str(model_answer)
    ground_truth = str(ground_truth)

    if is_float(ground_truth):
        normalized_answer = normalize_number_str(model_answer)
        return normalized_answer == float(ground_truth)

    if any(char in ground_truth for char in [",", ";"]):
        gt_elems = split_string(ground_truth)
        ma_elems = split_string(model_answer)
        if len(gt_elems) != len(ma_elems):
            return False
        comparisons = []
        for ma_elem, gt_elem in zip(ma_elems, gt_elems):
            if is_float(gt_elem):
                normalized_ma_elem = normalize_number_str(ma_elem)
                comparisons.append(normalized_ma_elem == float(gt_elem))
            else:
                comparisons.append(
                    normalize_str(ma_elem, remove_punct=False)
                    == normalize_str(gt_elem, remove_punct=False)
                )
        return all(comparisons)

    return normalize_str(model_answer) == normalize_str(ground_truth)

