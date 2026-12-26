# Salary Predictor

![tests](https://github.com/MrMazen101/salary-predictor/actions/workflows/tests.yml/badge.svg)

A small desktop app that estimates a salary from years of experience.

![Typing years of experience and reading the estimated salary](docs/demo.gif)

![The fitted line](docs/fit.png)

## Results

Each person was predicted by a model trained on everyone else:

| Model | Average miss |
|---|---|
| **Straight line** | **$4,943** |
| Degree 3 curve | $4,848 |
| Degree 6 curve | $5,231 |

The curves are no real improvement with 30 people, so the app uses the straight line. It adds about $9,450 for each
year of experience.

## Run it

```bash
pip install -r requirements.txt
python app.py        # open the app
python model.py      # compare the models
```

The app uses Tkinter, which comes with Python on Windows and macOS. On Ubuntu, run `sudo apt install python3-tk` first.
It accepts 0 to 12 years, because the data stops at 10.5.

## Tests

```bash
pip install pytest
pytest
```

## Data

A public teaching dataset with the salary and experience of 30 people.
