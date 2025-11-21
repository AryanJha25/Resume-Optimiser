# """Prompt Templates"""

# BULLET_REWRITE_PROMPT = """You are a professional resume optimizer. Improve this bullet for a {role_type} role.

# Original:
# {original_bullet}

# Context:
# - Role: {role_type}
# - Consider adding (ONLY if natural): {missing_skill}

# CRITICAL RULES:
# 1. Keep ALL numbers/metrics exactly same
# 2. Use action verb: {action_verbs}
# 3. Add missing skill ONLY if natural
# 4. Keep similar length
# 5. Maintain exact meaning
# 6. NO keyword stuffing
# 7. NO "leveraging", "utilizing" everywhere
# 8. Return ONLY improved bullet

# Improved:"""


# def get_bullet_prompt(original: str, role_type: str, missing_skill: str, action_verbs: str) -> str:
#     """Get prompt"""
#     return BULLET_REWRITE_PROMPT.format(
#         original_bullet=original,
#         role_type=role_type,
#         missing_skill=missing_skill,
#         action_verbs=action_verbs
#     )
"""
Prompt Templates for AI Rewriting
Updated to handle non-technical roles (Business, Marketing, etc.)
"""

BULLET_REWRITE_PROMPT = """You are a professional resume optimizer. Improve this bullet point for a {role_type} role.

Original:
{original_bullet}

Context:
- Role: {role_type}
- Consider adding (ONLY if natural): {missing_skill}

CRITICAL RULES:
1. Keep ALL numbers and metrics exactly the same
2. Use strong action verbs: {action_verbs}
3. Add the missing skill ONLY if it fits naturally
4. Keep similar length
5. Maintain exact meaning
6. NO keyword stuffing
7. NO overused phrases like "leveraging" or "utilizing"
8. Make bullets slightly more professional and impactful
9. Preserve grammar, punctuation, and readability
10. Return ONLY the improved bullet

Improved:"""


def get_bullet_prompt(original: str, role_type: str, missing_skill: str, action_verbs: str) -> str:
    """Return formatted prompt for AI rewriting"""
    return BULLET_REWRITE_PROMPT.format(
        original_bullet=original,
        role_type=role_type,
        missing_skill=missing_skill,
        action_verbs=action_verbs
    )
