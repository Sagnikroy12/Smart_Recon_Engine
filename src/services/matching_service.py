from rapidfuzz import process, fuzz
from typing import List, Tuple, Optional

def fuzzy_match_name(name: str, choices: List[str], threshold: float = 85.0) -> Optional[Tuple[str, float]]:
    """
    Find the best match for a name in a list of choices using fuzzy matching.
    Returns (best_match, score) or None if below threshold.
    """
    if not name or not choices:
        return None
    
    result = process.extractOne(name, choices, scorer=fuzz.WRatio)
    if result and result[1] >= threshold:
        return result[0], result[1]
    return None

def match_entities(entity_ref: str, target_list: List[str], email_ref: Optional[str] = None, target_emails: Optional[List[str]] = None, threshold: float = 85.0) -> Optional[str]:
    """
    Attempt to match an entity (e.g., employee) using email first, then name.
    """
    # 1. Try Exact Email Match
    if email_ref and target_emails and email_ref in target_emails:
        return email_ref # Or return corresponding name if mapping exists

    # 2. Try Fuzzy Name Match
    match = fuzzy_match_name(entity_ref, target_list, threshold)
    if match:
        return match[0]
        
    return None
