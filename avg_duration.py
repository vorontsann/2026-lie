from utils import *
from statistics import mean, stdev


def run(text):
    stories = split_stories(text)
    clean_mean = []
    result = []

    for story in stories:
        lines = split_lines(story)
        answers = []
        current = []

        for line in lines:
            if is_question(line):
                if current:
                    answers.append(current)
                    current = []
            else:
                current.append(line)
                if is_technical_pause(line):
                    answers.append(current)
                    current = []

        word_counts = []
        ede_counts = []

        for ans in answers:
            word_counts.append(sum(count_words(l) for l in ans))
            ede_counts.append(len(ans))

        avg_words = mean(word_counts) if word_counts else 0
        avg_ede = mean(ede_counts) if ede_counts else 0

        clean_mean.append((avg_words, avg_ede))

        std_words = stdev(word_counts) if len(word_counts) > 1 else 0
        std_ede = stdev(ede_counts) if len(ede_counts) > 1 else 0

        result.append({
            "avg_words": avg_words,
            "std_words": std_words,
            "avg_ede": avg_ede,
            "std_ede": std_ede
        })

    print("Task 2:", clean_mean)
    print(result)