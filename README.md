# SVM Decision Boundary Visualization

## Overview
This project demonstrates how a Support Vector Machine (SVM) classifies data by finding the optimal decision boundary between classes.

---

## What This Project Shows
- How SVM separates two classes using a linear boundary
- The concept of margin (maximum separation)
- How parameter **C** affects model behavior

---

## Key Concept
SVM finds the line that separates classes while maximizing the distance (margin) between them.

---

## Visualization
The plot shows:
- Data points (two classes)
- Decision boundary (solid line)
- Margins (dashed lines)

---

## Experiment
Change the value of **C** in the code:

- C = 0.1 → wider margin, more tolerance (underfitting)
- C = 1 → balanced
- C = 100 → tighter margin, less tolerance (overfitting)

---

## How to Run

```bash
pip install -r requirements.txt
python main.py