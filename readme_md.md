# Intelligent Career Path Finder

A command-line Python application that helps students and learners evaluate suitable career paths based on their skill ratings and interest levels, highlight skill gaps against target benchmarks, and generate a step-by-step learning roadmap.

## Overview

Traditional career assessments often focus on broad personality traits or non-technical fields, while job descriptions and learning roadmaps are scattered across multiple sources. This project provides a lightweight, zero-dependency Python CLI tool that calculates weighted match percentages, identifies immediate skill gaps (`current -> target`), and outlines a structured learning path.

## Key Features

* **Object-Oriented Architecture:** Uses an abstract base class (`Career`) along with `Student` and `CareerFinder` classes to encapsulate profile data, scoring logic, and recommendations.
* **Weighted Match Scoring:** Combines weighted averages of skill ratings (`1–5`) and interest ratings (`1–5`) using role-specific interest ratios (`0.4` for Software Developer, `0.6` for AI/ML Engineer, and `0.5` for Data Analyst).
* **Skill Gap Analysis:** Compares a student's current rating against target levels for key skills (`python`, `problem_solving`, `mathematics`, `data_analysis`).
* **Learning Roadmap:** Displays a numbered learning sequence tailored to the highest-ranked career match (such as Python, OOP, DSA, SQL, and Projects for Software Developer).
* **Crash-Proof Input Validation:** Validates non-empty name entry and enforces integer ratings within the `1–5` range using `while` loops and exception handling.
* **Zero External Libraries:** Built purely with Python's standard library (`abc`).

## Project Structure

* `Intelligent Carrer Path Finder.py` — Main CLI script containing the `Student`, `Career` (and subclasses), and `CareerFinder` classes along with input validation and display logic.
* `python_ppt.pptx` — Project presentation covering the abstract, problem statement, proposed workflow, advantages, future enhancements, and sample execution.

## How to Run

1. Ensure **Python 3** is installed on your system.
2. Clone or download this repository and open a terminal in the project directory.
3. Run the script:

```bash
python "Intelligent Carrer Path Finder.py"
```

## Sample Output

```text
Enter your name: Teja
Rate your python (1-5): 3
Rate your problem solving (1-5): 3
Rate your mathematics (1-5): 1
Rate your data analysis (1-5): 2
Rate your coding (1-5): 2
Rate your ai (1-5): 1
Rate your data (1-5): 2
Rate your business (1-5): 1

CAREER MATCHES
Software Developer: 52.0%
Data Analyst: 37.0%
AI/ML Engineer: 32.4%

Best career for <bound method Student.name of <__main__.Student object at 0x0000016D06D99BE0>>: Software Developer

SKILL GAPS (current -> target)
python: 3 -> 4
problem_solving: 3 -> 4

LEARNING ROADMAP
1. Python
2. OOP
```

## Future Enhancements

* **External Role & Skill Data:** Store career tracks, weights, targets, and roadmaps in external JSON or CSV files so new roles can be added without modifying source code.
* **Skill Alias & Normalization Support:** Map common abbreviations/aliases (such as `"js"`, `"k8s"`, or `"db"`) and normalize text inputs cleanly.
* **Fix `student.name` Output:** Decorate `Student.name` with `@property` (or invoke `student.name()`) so the student's name string prints cleanly instead of the bound method reference.
* **Expanded Role Coverage & Web Interface:** Add additional engineering tracks (such as Frontend, Backend, DevOps, and QA/Test) and build a lightweight Streamlit or Flask interface with downloadable study checklists.