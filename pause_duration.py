from utils import *
from statistics import mean, stdev
import re


def run(text):
    stories = split_stories(text)

    for i, story in enumerate(stories):
        filled = []
        unfilled = []

        for token in story.split():
            if is_filled_pause(token):
                filled.append(int(re.findall(r'\d+', token)[0]))
            if is_unfilled_pause(token):
                unfilled.append(int(re.findall(r'\d+', token)[0]))

        print("Task 5: ")
        print(f"\nStory {i+1}")

        print("Filled pause duration:",
              "avg=", mean(filled) if filled else 0,
              "std=", stdev(filled) if len(filled) > 1 else 0)

        print("Unfilled pause duration:",
              "avg=", mean(unfilled) if unfilled else 0,
              "std=", stdev(unfilled) if len(unfilled) > 1 else 0)
