from utils import *


def is_technical_marker(line):
    return line.strip() == "!!!"


def run(text):
    stories = split_stories(text)

    for i, story in enumerate(stories):
        lines = split_lines(story)

        answers = []
        current = []

        for line in lines:
            # ❗ игнорируем технические строки
            if is_technical_marker(line):
                continue

            if is_question(line):
                if current:
                    answers.append(current)
                    current = []
            else:
                current.append(line)
                if is_technical_pause(line):
                    answers.append(current)
                    current = []

        print(f"\n========== Story {i+1} ==========")

        for j, ans in enumerate(answers):
            # ❗ дополнительная фильтрация
            clean_ans = [l for l in ans if not is_technical_marker(l)]

            words = sum(count_words(l) for l in clean_ans)
            ede = len(clean_ans)

            print(f"\n--- Answer {j+1} ---")
            print(f"\nWords = {words}")
            print(f"EDE = {ede}")
            