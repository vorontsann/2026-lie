from utils import load_file

import duration
import avg_duration
import edu_types
import pauses_count
import pause_duration
import mistakes
import corrections
import elongated


def main():
    text = load_file("002.txt")

    duration.run(text)
    avg_duration.run(text)
    edu_types.run(text)
    pauses_count.run(text)
    pause_duration.run(text)
    mistakes.run(text)
    corrections.run(text)
    elongated.run(text)


if __name__ == "__main__":
    main()