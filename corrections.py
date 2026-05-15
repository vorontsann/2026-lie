from utils import *


def run(text):
    stories = split_stories(text)

    for i, story in enumerate(stories):
        lines = split_lines(story)
        corr = [l for l in lines if '||' in l]

        print("Task 7: ")
        print(f"Story {i+1} corrections count: ", len(corr))
        for c in corr:
            print(c)
