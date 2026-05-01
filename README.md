# 🌱 Growing Code — Python Fundamentals Through Garden Data

> *"Programming, like gardening, is about nurturing growth."*

A project from **École 42** — exploring Python's core building blocks through community garden scenarios.

**Author:** belaindr

---

## 📋 About

**Growing Code** is an introductory Python project where each exercise tackles a real-world garden management task. From printing a welcome message to managing a seed inventory with type annotations, every exercise introduces a fundamental programming concept in a practical context.

---

## 🗂️ Project Structure

```
.
├── ex0/
│   └── ft_hello_garden.py
├── ex1/
│   └── ft_garden_name.py
├── ex2/
│   └── ft_plot_area.py
├── ex3/
│   └── ft_harvest_total.py
├── ex4/
│   └── ft_plant_age.py
├── ex5/
│   └── ft_water_reminder.py
├── ex6/
│   ├── ft_count_harvest_iterative.py
│   └── ft_count_harvest_recursive.py
└── ex7/
    └── ft_seed_inventory.py
```

---

## 🧩 Exercises

### Exercise 0 — Hello Garden
**File:** `ex0/ft_hello_garden.py`

Prints a welcome message to the garden community.

```
Hello, Garden Community!
```

---

### Exercise 1 — Garden Name
**File:** `ex1/ft_garden_name.py`

Asks for a garden name and displays it with a fixed status message.

```
Enter garden name: Community Garden
Garden: Community Garden
Status: Growing well!
```

---

### Exercise 2 — Garden Plot Area
**File:** `ex2/ft_plot_area.py`

Asks for length and width of a rectangular plot, then computes its area.

```
Enter length: 5
Enter width: 3
Plot area: 15
```

---

### Exercise 3 — Harvest Total
**File:** `ex3/ft_harvest_total.py`

Collects harvest weights over three days and displays the total.

```
Day 1 harvest: 5
Day 2 harvest: 8
Day 3 harvest: 3
Total harvest: 16
```

---

### Exercise 4 — Plant Age Check
**File:** `ex4/ft_plant_age.py`

Checks whether a plant is ready to harvest (strictly more than 60 days old).

```
Enter plant age in days: 75
Plant is ready to harvest!
```

```
Enter plant age in days: 45
Plant needs more time to grow.
```

---

### Exercise 5 — Water Reminder
**File:** `ex5/ft_water_reminder.py`

Warns if the plants haven't been watered in more than 2 days.

```
Days since last watering: 4
Water the plants!
```

```
Days since last watering: 1
Plants are fine
```

---

### Exercise 6 — Count to Harvest
**Files:** `ex6/ft_count_harvest_iterative.py`, `ex6/ft_count_harvest_recursive.py`

Counts from 1 to a given number of days, then announces harvest time — implemented both **iteratively** and **recursively**.

```
Days until harvest: 5
Day 1
Day 2
Day 3
Day 4
Day 5
Harvest time!
```

---

### Exercise 7 — Seed Inventory with Type Annotations
**File:** `ex7/ft_seed_inventory.py`

Displays seed inventory information based on unit type. Requires **Python type hints** and passes `mypy` checks.

```python
def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
```

Supported units: `packets`, `grams`, `area`. Any other unit prints `Unknown unit type`.

```
ft_seed_inventory("tomato", 15, "packets")  → Tomato seeds: 15 packets available
ft_seed_inventory("carrot", 8, "grams")     → Carrot seeds: 8 grams total
ft_seed_inventory("lettuce", 12, "area")    → Lettuce seeds: covers 12 square meters
```

---

## ⚙️ General Rules

- Python **3.10+** required
- Code must follow **flake8** linter standards
- Each exercise lives in its **own file**
- Each file contains **only the requested function** — no `if __name__ == "__main__"` blocks, no code outside functions
- Type hints are optional for ex0–ex6, **required** for ex7 (checked with `mypy`)

---

## 🧪 Testing

A `main.py` helper file is provided to import and run each function automatically.

```bash
python3 main.py
```

Make sure your exercise files are in the same directory as `main.py`.

---

## 📦 Submission

Push your work to your Git repository. Only the files requested by each exercise need to be submitted. Be ready to explain your code, trace through execution, and modify solutions during peer evaluation.
