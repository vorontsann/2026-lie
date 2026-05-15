import re


def load_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()


def split_stories(text):
    stories = re.split(r'\n!!!\n', text)
    return [s.strip() for s in stories if s.strip()]


def split_lines(story):
    return [line.strip() for line in story.split('\n') if line.strip()]


def is_question(line):
    return line.endswith('\\')


def is_technical_pause(line):
    return re.search(r'%\d+', line)


def is_filled_pause(token):
    return re.match(r'[а-яёa-z]+\d+', token)


def is_unfilled_pause(token):
    return re.match(r'∙∙\d+', token)


def count_words(line):
    tokens = line.split()
    words = [t for t in tokens if not is_filled_pause(t) and not is_unfilled_pause(t)]
    return len(words)
