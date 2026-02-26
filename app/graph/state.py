from typing import TypedDict, Dict, List, Annotated


def _take_last(a, b):
    """Reducer that takes the last value (most recent update)"""
    return b if b is not None else a


def _merge_dicts(a, b):
    """Merge two dicts, preferring the most recent non-empty value"""
    if not a:
        return b
    if not b:
        return a
    return {**a, **b}


class ClaimState(TypedDict):
    claim_id: Annotated[str, _take_last]
    pages: List[Dict]
    classified: Annotated[Dict[str, List[str]], _merge_dicts]
    id_data: Annotated[Dict, _merge_dicts]
    discharge_data: Annotated[Dict, _merge_dicts]
    bill_data: Annotated[Dict, _merge_dicts]
    result: Annotated[Dict, _merge_dicts]
