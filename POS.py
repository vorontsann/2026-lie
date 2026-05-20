from utils import *
from razdel import tokenize
from pymorphy3 import MorphAnalyzer
import re

morph = MorphAnalyzer()

# Личные местоимения
FIRST_PERSON = {
    "я", "мы", "меня", "мне", "мной",
    "нас", "нам", "нами"
}

SECOND_PERSON = {
    "ты", "вы", "тебя", "тебе", "тобой",
    "вас", "вам", "вами"
}

THIRD_PERSON = {
    "он", "она", "оно", "они",
    "его", "ее", "её", "их",
    "ему", "ей", "им",
    "ими", "нем", "нём", "ней"
}

# Неопределённые местоимения
INDEFINITE_PRONOUNS = {
    "кто-то", "что-то",
    "кто-нибудь", "что-нибудь",
    "кто-либо", "что-либо",
    "некто", "нечто",
    "какой-то", "какой-нибудь",
    "какой-либо", "некоторый",
    "несколько"
}


def clean_text(text):

    text = re.sub(r'\{.*?\}', ' ', text)

    text = re.sub(r'∙∙\d+', ' ', text)
    text = re.sub(r'[а-яё]+\d+', ' ', text, flags=re.IGNORECASE)

    text = re.sub(r'[%=|/\\]', ' ', text)

    return text.lower()


def ipm(count, total_words):

    if total_words == 0:
        return 0

    return count * 1_000_000 / total_words


def run(text):

    stories = split_stories(text)

    for i, story in enumerate(stories):

        lines = split_lines(story)

        speaker_lines = [
            line for line in lines
            if not is_question(line) and line.strip() != "!!!"
        ]

        story_text = " ".join(speaker_lines)

        clean_story = clean_text(story_text)

        tokens = [t.text for t in tokenize(clean_story)]

        words = [
            t for t in tokens
            if re.match(r'[а-яё-]+$', t)
        ]

        total_words = len(words)

        nouns = 0
        adjectives = 0
        verbs = 0

        first_pron = 0
        second_pron = 0
        third_pron = 0

        indefinite_pron = 0

        for token in words:

            parsed = morph.parse(token)[0]
            pos = parsed.tag.POS

            # Основные части речи
            if pos == 'NOUN':
                nouns += 1

            elif pos in ['ADJF', 'ADJS']:
                adjectives += 1

            elif pos in ['VERB', 'INFN']:
                verbs += 1

            # Личные местоимения
            if token in FIRST_PERSON:
                first_pron += 1

            if token in SECOND_PERSON:
                second_pron += 1

            if token in THIRD_PERSON:
                third_pron += 1

            # Неопределённые местоимения
            if token in INDEFINITE_PRONOUNS:
                indefinite_pron += 1

        print(f"\n========== Story {i+1} ==========")

        print(f"\nКоличество слов в ответах: {total_words}")

        print("\n--- Части речи ---")

        print(
            f"Существительные: {nouns} | "
            f"IPM = {ipm(nouns, total_words):.2f}"
        )

        print(
            f"Прилагательные: {adjectives} | "
            f"IPM = {ipm(adjectives, total_words):.2f}"
        )

        print(
            f"Глаголы: {verbs} | "
            f"IPM = {ipm(verbs, total_words):.2f}"
        )

        print("\n--- Личные местоимения ---")

        print(
            f"1 лицо: {first_pron} | "
            f"IPM = {ipm(first_pron, total_words):.2f}"
        )

        print(
            f"2 лицо: {second_pron} | "
            f"IPM = {ipm(second_pron, total_words):.2f}"
        )

        print(
            f"3 лицо: {third_pron} | "
            f"IPM = {ipm(third_pron, total_words):.2f}"
        )

        print("\n--- Неопределённые местоимения ---")

        print(
            f"Неопределённые: {indefinite_pron} | "
            f"IPM = {ipm(indefinite_pron, total_words):.2f}"
        )
