from utils import *
from statistics import mean, stdev


def classify(line):
    final = line.endswith('//') or line.endswith('.')
    nonfinal = line.endswith('/') or line.endswith(',')
    complete = '.' in line or ',' in line

    if final and complete:
        return "final_complete"
    elif nonfinal and complete:
        return "nonfinal_complete"
    elif final:
        return "final_incomplete"
    else:
        return "nonfinal_incomplete"


def run(text):
    stories = split_stories(text)
    summon = []

    for story in stories:
        lines = split_lines(story)
        counts = {
            "final_complete": 0,
            "nonfinal_complete": 0,
            "final_incomplete": 0,
            "nonfinal_incomplete": 0
        }

        for line in lines:
            if not is_question(line):
                counts[classify(line)] += 1

        summon.append(counts)

    for i, story in enumerate(stories):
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

        stats = {
            "final_complete": [],
            "nonfinal_complete": [],
            "final_incomplete": [],
            "nonfinal_incomplete": []
        }

        for ans in answers:
            counts = {
                "final_complete": 0,
                "nonfinal_complete": 0,
                "final_incomplete": 0,
                "nonfinal_incomplete": 0
            }

            for line in ans:
                counts[classify(line)] += 1

            for key in stats:
                stats[key].append(counts[key])

        print(f"\nStory {i+1}")
        for key in stats:
            avg = mean(stats[key]) if stats[key] else 0
            std = stdev(stats[key]) if len(stats[key]) > 1 else 0
            print(f"{key}: avg={avg}, std={std}")

    print("Task 3: ", summon)
