"""retrieval_module.py
Retrieves best matching FAQ/notice for unknown or general queries.
Uses difflib.get_close_matches from the standard library for fuzzy matching.
"""

import difflib
from typing import Optional, Tuple, List
from data_module import get_faqs, get_notices

def retrieve_from_faqs(query: str, cutoff: float = 0.5) -> Optional[Tuple[str, str]]:
    faqs = get_faqs()
    questions = [q for q,a in faqs]
    # get best match
    matches = difflib.get_close_matches(query.lower(), [q.lower() for q in questions], n=1, cutoff=cutoff)
    if matches:
        matched_q = matches[0]
        # find original question-answer pair
        for q,a in faqs:
            if q.lower() == matched_q:
                return (q, a)
    return None

def retrieve_from_notices(query: str, cutoff: float = 0.3) -> Optional[dict]:
    notices = get_notices()
    titles = [n['title'] for n in notices]
    matches = difflib.get_close_matches(query.lower(), [t.lower() for t in titles], n=1, cutoff=cutoff)
    if matches:
        matched_title = matches[0]
        for n in notices:
            if n['title'].lower() == matched_title:
                return n
    return None

def retrieve_best(query: str) -> str:
    """Try FAQs first, then notices, else return a generic fallback."""
    faq = retrieve_from_faqs(query, cutoff=0.5)
    if faq:
        return f"FAQ matched:\nQ: {faq[0]}\nA: {faq[1]}"
    notice = retrieve_from_notices(query, cutoff=0.3)
    if notice:
        return f"Notice matched:\nTitle: {notice['title']}\nDate: {notice['date']}\n{notice['content']}"
    return "Sorry, I couldn't find a direct answer. You can contact the registrar or check the student portal for more details."
