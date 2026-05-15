from utils import *


def run(text):
    stories = split_stories(text)
    results = []

    for story in stories:
        filled = 0
        unfilled = 0

        for token in story.split():
            if is_filled_pause(token):
                filled += 1
            if is_unfilled_pause(token):
                unfilled += 1

        results.append((filled, unfilled))

    print("Task 4:", results)
