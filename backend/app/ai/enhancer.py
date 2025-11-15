# Mock enhancer: lightly rewrites the parsed data and injects recommended keywords

def enhance_resume_mock(parsed: dict, ats_before: dict) -> dict:
    # In production: call OpenAI/Gemini with a prompt to rewrite + optimize
    enhanced = dict(parsed)
    # If raw_text exists, create a simple enhanced version
    raw = parsed.get('raw_text', '')
    if raw:
        # simple "enhancement": uppercase headings and append recommended bullets
        enhanced['enhanced_text'] = raw.strip() + '\n\n[Enhanced by Mock LLM]\n- Improved phrasing.\n- Added keywords: python, sql, aws.'
    else:
        enhanced['enhanced_text'] = 'Generated resume content (mock). Include Python, SQL, AWS, Docker.'

    return enhanced
