# Digital Health Insights: Global Breast Cancer Prevalence

**An interactive, high level visualization dashboard to explore top global breast cancer prevalence, incidence, and mortality using Python and D3.js.**
* **Live Demo:** [Open Interactive Dashboard](https://arefa123.github.io/Breast-Cancer-Prevalence/)
## Overview

Epidemiological cancer datasets are often distributed as large, raw CSV files that are difficult to inspect and compare across regions. This project provides a reproducible **Python** data-cleaning pipeline paired with a responsive, standalone **HTML / D3.js** interactive dashboard designed for public health researchers and students.

It transforms raw country-level data into actionable visual insights and runs seamlessly as a responsive website (via GitHub Pages) or inside **Try Omarchy**[cite: 6].

> **Data Note:** The default values embedded in `index.html` are illustrative sample data structured to match a 5-year prevalence reference window (e.g., 2020–2024). Use `process_data.py` to clean and export official WHO/IARC GLOBOCAN CSV datasets into the same JSON format.

## Interactive Dashboard

* **Live Demo:** `https://<your-username>.github.io/<your-repo-name>/` *(replace with your GitHub Pages link)*
* **Local / Omarchy:** Open `index.html` directly in any modern web browser (including Chromium inside Try Omarchy).

## Features

* **Interactive Choropleth World Map** – Color-coded global map with scroll-to-zoom, drag-to-pan, and dynamic hover tooltips showing exact country-level metrics.
* **Linked Regional Bar Chart** – Automatically ranks the top countries based on the selected metric and region.
* **Dynamic KPI Summary Cards** – Displays the number of selected countries, regional average rate, and the highest-burden country in real time.
* **Metric Switcher** – Toggle between **5-Year Prevalence**, **Incidence Rate (ASR)**, and **Mortality Rate (ASR)** per 100,000 women.
* **Region Filter & Reset Controls** – Filter globally or isolate Europe, Americas, Asia, Oceania, or Africa, with a one-click reset button.

## Tech Stack

* **Python (`pandas`, `json`)** – Data cleaning, column standardization, missing-value handling, and JSON export (`process_data.py`).
* **HTML5 / CSS3** – Responsive dark-mode dashboard layout using CSS Grid.
* **D3.js v7 & TopoJSON (Observable ecosystem)** – Interactive data binding, color scales, world map projection, zooming, and linked bar chart animations[cite: 6].

## Project Structure

```text
├── index.html          # Standalone interactive D3.js dashboard (Try Omarchy / GitHub Pages)
├── process_data.py     # Python data cleaning & JSON export pipeline
├── README.md           # Project documentation
└── Showcase/           # (Optional) Screenshots of the dashboard
