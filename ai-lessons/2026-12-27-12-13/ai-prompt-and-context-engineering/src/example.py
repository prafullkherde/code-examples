import json
from typing import List, Dict

def _validate_message(msg: Dict) -> None:
    """Validate that a message dict contains required keys.

    Raises:
        ValueError: If the message is not a dict or missing required keys.
    """
    if not isinstance(msg, dict):
        raise ValueError('each message must be a dict')
    if 'role' not in msg or 'content' not in msg:
        raise ValueError('message missing required keys: role, content')
    if not isinstance(msg['role'], str) or not isinstance(msg['content'], str):
        raise ValueError('role and content must be strings')

def build_prompt(messages: List[Dict], max_tokens: int) -> List[Dict]:
    """Return a list of messages that fits within ``max_tokens``.

    The function validates each message against a minimal schema and adds
    them sequentially until the next message would cause the total length of
    all ``content`` strings to exceed ``max_tokens``. Length is approximated
    by ``len(content)`` which works for the lesson.

    Args:
        messages: Ordered list of message dicts.
        max_tokens: Maximum allowed total token count (approximate).

    Returns:
        A new list containing the accepted messages.

    Raises:
        ValueError: If a message fails validation or the budget is exceeded.
    """
    used = 0
    result: List[Dict] = []
    for msg in messages:
        _validate_message(msg)
        msg_len = len(msg['content'])
        if used + msg_len > max_tokens:
            raise ValueError('budget exceeded')
        used += msg_len
        result.append(msg)
    return result

if __name__ == '__main__':
    demo_messages = [
        {'role': 'system', 'content': 'You are a helpful assistant.'},
        {'role': 'user', 'content': 'Explain recursion.'},
        {'role': 'assistant', 'content': 'Recursion is a function calling itself.'},
    ]
    try:
        prompt = build_prompt(demo_messages, max_tokens=100)
        print('Built prompt:', json.dumps(prompt, indent=2))
    except ValueError as e:
        print('Error building prompt:', e)
