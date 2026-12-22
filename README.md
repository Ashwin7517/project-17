# project-17: Health & Habits

Calculate health metrics and keep a habit streak log.

Three complete, standalone Python 3 applications. Standard library only — no dependencies to install.

| Application | What it does | Run |
| --- | --- | --- |
| [bmi_calculator](bmi_calculator/) | Compute Body Mass Index, its category, and the healthy weight range for a height. | `cd bmi_calculator && python3 bmi_calculator.py --help` |
| [calorie_estimator](calorie_estimator/) | Estimate basal metabolic rate via Mifflin-St Jeor and daily calories for a goal. | `cd calorie_estimator && python3 calorie_estimator.py --help` |
| [habit_tracker](habit_tracker/) | Record daily habit completions in JSON and compute current and longest streaks. | `cd habit_tracker && python3 habit_tracker.py --help` |

## Test everything in this repo

```sh
for d in */; do (cd "$d" && python3 -m unittest discover -p 'test_*.py'); done
```
