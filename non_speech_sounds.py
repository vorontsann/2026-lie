from utils import *


def run(text):
    stories = split_stories(text)

    markers = [
        "{СМЕХ}",
        "{ВЫДОХ}",
        "{ВЗДОХ}",
        "{КАШЕЛЬ}",
        "{НЕРЕЧ}"
    ]

    for i, story in enumerate(stories):
        print(f"\n========== Story {i+1} ==========")

        lines = split_lines(story)

        for marker in markers:
            count = story.count(marker)

            print(f"\n{marker}: {count}")

            # ЭДЕ с данной конструкцией
            marker_lines = [line for line in lines if marker in line]

            if marker_lines:
                print("EDE with marker:")

                for line in marker_lines:
                    print(line)
            else:
                print("No occurrences")