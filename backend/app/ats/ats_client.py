# Mock ATS scoring client

def get_ats_score_mock(parsed_resume: dict) -> dict:
    # Very naive scoring: count keywords presence
    text = ''
    if 'raw_text' in parsed_resume:
        text = parsed_resume['raw_text'].lower()
    else:
        # flatten fields
        text = ' '.join([str(v).lower() for v in parsed_resume.values()])

    keywords = ['python', 'sql', 'aws', 'docker', 'api', 'rest']
    found = [k for k in keywords if k in text]
    score = min(100, 30 + 10 * len(found))
    missing = [k for k in keywords if k not in found]
    return {'score': score, 'found_keywords': found, 'missing_keywords': missing}
