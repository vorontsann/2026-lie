from utils import *
import re


def run(text):
    stories = split_stories(text)
    results = []

    for story in stories:
        matches = re.findall(r'([а-яё])-\1', story)
        results.append(len(matches))

    print("Task 8:", results)
