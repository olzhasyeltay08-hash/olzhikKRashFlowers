import json


def save_score(score):

    data = {

        "highscore": score

    }

    with open(
        "data/scores.json",
        "w"
    ) as file:

        json.dump(data, file)


def load_score():

    try:

        with open(
            "data/scores.json",
            "r"
        ) as file:

            data = json.load(file)

            return data["highscore"]

    except:

        return 0