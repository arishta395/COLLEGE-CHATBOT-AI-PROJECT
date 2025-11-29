"""nlu_module.py
Simple rule-based NLU using keyword matching and regex.
Exposes detect_intent(query) -> dict with keys: intent, entities
"""

import re

INTENT_KEYWORDS = {
    'timetable': [r'timetable', r'next class', r'when is my', r'when.*class', r'what time.*class', r'schedule'],
    'profile': [r'profile', r'my details', r'student details', r'my name', r'my email'],
    'notices': [r'notice', r'notices', r'event', r'events', r'announcement'],
    'faqs': [r'faq', r'how', r'what is', r'where is', r'how to', r'how do i'],
    'exit': [r'exit', r'quit', r'bye', r'goodbye']
}

def detect_intent(query: str) -> dict:
    """Detects intent from the query string. Returns dict: {'intent': str, 'entities': dict}"""
    q = query.lower().strip()
    # quick exit detection
    for intent, patterns in INTENT_KEYWORDS.items():
        for pat in patterns:
            if re.search(pat, q):
                # simple entity extraction: look for student ids like S101
                sid_match = re.search(r's\d{3}', q.upper())
                entities = {}
                if sid_match:
                    entities['student_id'] = sid_match.group(0)
                return {'intent': intent, 'entities': entities}
    # fallback
    return {'intent': 'unknown', 'entities': {}}
