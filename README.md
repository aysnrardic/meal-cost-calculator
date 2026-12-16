# Meal Cost Calculator

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Initial%20prototype-lightgrey?style=flat-square)

Final project — Introduction to Programming (Python), ReDI School Denmark | 2026

## Project Overview

During my culinary training at Hotel- og Restaurantskolen in Denmark, I learned to calculate food costs using manual kitchen costing worksheets. These calculations help food businesses understand ingredient costs, account for preparation losses and determine suitable selling prices.

I wanted to explore how programming could simplify this manual process. As my final project at ReDI School, I developed a Python prototype inspired by the Danish pre-calculation worksheet known as *Forkalkulation C (C-skema)*.

The current version focuses on the first stage of this workflow: calculating the ingredient cost of a single serving. The long-term goal is to automate the complete costing process, from ingredient costs to selling prices and contribution margins.

## Current Features

- Define ingredients with purchase prices, prepared quantities and conversion factors.
- Calculate individual ingredient costs, including preparation losses where applicable.
- Calculate the total ingredient cost for one serving.
- Display an ingredient-by-ingredient cost breakdown in Danish kroner (DKK).
- Reuse the `Ingredient` and `Meal` classes for different recipes by changing the input data in the script.

## Calculation Method

The calculation is based on the conversion factor (*omregningstal*) used in professional kitchen costing.

```text
Ingredient cost = Prepared quantity × Unit purchase price × Conversion factor
Total ingredient cost = Sum of individual ingredient costs
```

In the current code, the conversion factor is named `waste_factor`. A factor of 1.0 means no adjustment is required. Factors above 1.0 account for preparation losses. The factors are supplied manually rather than calculated by the program.

For consistency, purchase prices and quantities must use matching units, such as DKK per kilogram and kilograms, or DKK per litre and litres. The original worksheet uses purchase prices excluding VAT.

## Example

The prototype uses Crispy Pork Belly with Parsley Sauce as an example dish.

| Ingredient | Calculated cost (DKK) |
|---|---:|
| Sliced pork belly | 14.00 |
| Potatoes | 4.12 |
| Butter | 0.71 |
| Wheat flour | 0.06 |
| Milk | 1.75 |
| Lemon | 0.14 |
| Parsley | 0.49 |
| **Total ingredient cost per serving** | **21.27** |

The example uses the original project's input values for demonstration. Supplier prices, VAT treatment and the lemon price unit have not been independently verified. The result is not a complete restaurant cost or selling price. The program rounds displayed costs to two decimal places and calculates the total from unrounded values.

## Technologies and Programming Concepts

- Python
- Object-oriented programming (OOP)
- Classes, objects, attributes and methods
- Lists, loops and conditional statements
- Arithmetic operations and rounding

## How to Run

Python 3 is required. No external libraries are needed.

From the project directory, run:

```bash
python meal_cost_calculator.py
```

To calculate another dish, edit the ingredient values and meal name in the script.

## Future Development

The current prototype is a starting point for digitising the complete C-skema workflow. Future improvements could include:

- Automatic calculation of waste percentages and conversion factors from raw and prepared weights.
- Unit conversion, input validation and configurable portion sizes.
- Additional costs for spices and miscellaneous items.
- Batch costing and reusable prepared components, such as sauces and stocks.
- Target contribution margins and gross calculation factors.
- Gross and net selling prices, price rounding, VAT and applicable service-related costs.
- Contribution amount and contribution margin verification.
- A user interface and exportable digital costing worksheets.

## Project Inspiration

Hotel- og Restaurantskolen — *Køkken-Kalkulation* (2020) and the C-skema costing worksheets used during my culinary training.

This is an independent educational programming project inspired by the costing method, not an official application of Hotel- og Restaurantskolen.
