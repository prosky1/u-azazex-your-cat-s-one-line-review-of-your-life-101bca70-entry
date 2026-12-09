import os

REVIEW = (
    "I knocked his phone into the sink at 6:40; he missed Priya's "
    "'last chance' call, lost the job, and now feeds me at noon "
    "before our nap. Five stars\u2014unemployment suits us."
)


def main():
    assert 1 <= len(REVIEW) <= 199
    assert "\n" not in REVIEW
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
