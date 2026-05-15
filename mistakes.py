from utils import *


def run(text):
    stories = split_stories(text)

    for i, story in enumerate(stories):
        lines = split_lines(story)

        mistake_lines = [l for l in lines if '=' in l]
        count = sum(l.count('=') for l in lines)

        print("Task 6: ")
        print(f"\nStory {i+1}")
        print("Total mistakes:", count)
        print("EDE with mistakes:")

        for line in mistake_lines:
            print(line)
