# Python Libraries Learning Sprint

A four-day hands-on learning sprint covering **NumPy**, **Pandas**, **Matplotlib**, and **PyTorch** through Jupyter notebook notes, standalone practice scripts, and small sample datasets.

This repository documents what I practised and built while learning the basics of these libraries as a first-year B.Tech CSE student. It is a beginner foundation repository, not a complete reference or production codebase.

---

## Features & Topics Covered

- **Day 1 — NumPy (`numpy.ipynb`, `numpy_practice.py`, `numpy_mini_task.py`)**:
  - Array creation (`array`, `arange`, `linspace`, `zeros`, `ones`) and properties (`shape`, `ndim`, `size`, `dtype`)
  - Indexing, slicing, reshaping, flattening, element-wise arithmetic, aggregations, boolean filtering, and broadcasting
  - Mini task: student marks analysis across 5 students and 3 subjects (totals, averages, highest scorer, subject averages, marks above 80, subject maximums)
- **Day 2 — Pandas (`pandas.ipynb`, `pandas_sales_analysis.py`)**:
  - `Series` and `DataFrame` basics, loading CSVs with `read_csv()`, inspecting with `head()`, `tail()`, `shape`, `columns`, `info()`, and `describe()`
  - Column selection, `.iloc` / `.loc`, single and multi-condition filtering, missing-value detection (`isnull().sum()`) and filling (`fillna()`), creating a `Revenue` column, sorting, and `groupby()` aggregations by `Category` and `City`
- **Day 3 — Matplotlib (`matplotlib.ipynb`, `matplotlib_practice.py`)**:
  - Plotting daily revenue (line chart), revenue by category (bar chart), units vs. revenue (scatter plot), and revenue distribution (histogram)
  - Chart labels, titles, legends, grid lines, figure sizing, and saving a chart to `revenue_by_category.png` via `plt.savefig()`
- **Day 4 — PyTorch (`pytorch_basics.ipynb`, `pytorch_practice.py`, `pytorch_mini_task.py`)**:
  - Tensor creation, properties, indexing, math, aggregations, NumPy ↔ PyTorch conversion, Autograd (`requires_grad=True`, `backward()`), and CPU/CUDA device check
  - Mini task: linear regression (`nn.Linear(1, 1)`, `MSELoss`, `SGD`) trained for 1000 epochs on `y = 4x + 1`

---

## Tech Stack

- **Language:** Python 3
- **Libraries:** NumPy, Pandas, Matplotlib, PyTorch
- **Formats:** Python scripts (`.py`), Jupyter Notebooks (`.ipynb`), CSV datasets (`.csv`)

---

## Setup & Run

1. **Clone the repository and enter the folder:**

   ```bash
   git clone https://github.com/luthfan-tech/python-libs.git
   cd python-libs
   ```

2. **Create and activate a virtual environment (recommended):**

   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

   *(Optional)* Install Jupyter if you want to run the `.ipynb` notebooks in JupyterLab/Notebook instead of VS Code:

   ```bash
   pip install jupyter
   ```

4. **Run any script from the repository root** *(scripts load CSV files using relative paths)*:

   ```bash
   # Day 1 — NumPy
   python numpy_practice.py
   python numpy_mini_task.py

   # Day 2 — Pandas
   python pandas_sales_analysis.py

   # Day 3 — Matplotlib (opens plot windows and saves revenue_by_category.png)
   python matplotlib_practice.py

   # Day 4 — PyTorch
   python pytorch_practice.py
   python pytorch_mini_task.py
   ```

---

## Project Structure

```text
python-libs/
├── .gitignore
├── requirements.txt
├── README.md
├── numpy.ipynb                  # Day 1 notes and examples
├── numpy_practice.py            # 15 NumPy practice exercises
├── numpy_mini_task.py           # Student marks analysis mini task
├── pandas.ipynb                 # Day 2 notes and examples
├── pandas_sales_analysis.py     # 15 Pandas sales analysis exercises
├── sales_data.csv               # Sample sales data used by pandas_sales_analysis.py
├── cleaned_sales_data.csv       # Sample cleaned sales dataset (Product_Category, Units_Sold, Revenue, Region)
├── matplotlib.ipynb             # Day 3 notes and examples
├── matplotlib_practice.py       # 5 Matplotlib chart exercises
├── matplotlib_sales_data.csv    # Sample sales data used by matplotlib_practice.py
├── pytorch_basics.ipynb         # Day 4 notes and examples
├── pytorch_practice.py          # 8 PyTorch tensor and autograd exercises
└── pytorch_mini_task.py         # Linear regression training loop mini task
```

---

## Screenshots / Demo

- `TODO: Add screenshots of generated Matplotlib charts (e.g., revenue_by_category.png) and sample terminal outputs.`
