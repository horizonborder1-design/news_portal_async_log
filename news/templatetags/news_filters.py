import re
from django import template

register = template.Library()

BAD_WORDS = ['редиска'] 

@register.filter
def censor(value):
    if not isinstance(value, str):
        raise TypeError("Фильтр принимает только строки")
    
    text = value
    for word in BAD_WORDS:
        pattern = re.compile(rf'\b{re.escape(word)}\b', re.IGNORECASE)
        
        def replacer(match):
            original = match.group(0)
            return original[0] + '*' * (len(original) - 1)
            
        text = pattern.sub(replacer, text)
        
    return text