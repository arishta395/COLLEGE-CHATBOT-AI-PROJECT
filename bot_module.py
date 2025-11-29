"""bot_module.py
Integrates NLU, Data, and Retrieval modules to produce responses.
"""

from nlu_module import detect_intent
from data_module import get_student_details, get_timetable, get_notices
from retrieval_module import retrieve_best

def handle_query(query: str) -> str:
    intent_data = detect_intent(query)
    intent = intent_data.get('intent')
    entities = intent_data.get('entities', {})

    if intent == 'exit':
        return 'exit'  # signal to main to end

    if intent == 'profile':
        sid = entities.get('student_id')
        if sid:
            details = get_student_details(sid)
            if details:
                lines = [f"{k.capitalize()}: {v}" for k,v in details.items()]
                return "Student Details:\n" + "\n".join(lines)
            return f"No student found with id {sid}."
        # fallback: return list of sample students
        students = get_student_details()
        sample = '\n'.join([f"{k}: {v['name']} ({v['department']})" for k,v in students.items()])
        return "Known students:\n" + sample

    if intent == 'timetable':
        sid = entities.get('student_id')
        tt = get_timetable(sid)
        if not tt:
            return "No timetable available."
        lines = [f"{row['day']} {row['time']} - {row['course']} @ {row['venue']}" for row in tt]
        return "Timetable:\n" + "\n".join(lines)

    if intent == 'notices':
        notices = get_notices()
        lines = [f"{n['date']} - {n['title']}: {n['content']}" for n in notices]
        return "Notices:\n" + "\n".join(lines)

    # for faqs or unknown intents, use retrieval
    result = retrieve_best(query)
    return result
