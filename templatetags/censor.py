import re

from django import template

register = template.Library()

BAD_WORDS = ('редиска', 'блин', 'дурак')

WORD_RE = re.compile(r'[А-Яа-яЁёA-Za-z]+')


@register.filter(name='censor')
def censor(value):
    if not isinstance(value, str):
        raise TypeError('Фильтр censor можно применять только к строковому типу')

    def replace(match):
        word = match.group(0)
        if word.lower() in BAD_WORDS:
            return word[0] + '*' * (len(word) - 1)
        return word

    return WORD_RE.sub(replace, value)