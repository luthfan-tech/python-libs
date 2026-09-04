# Python Libraries Learning Sprint

A four-day hands-on learning sprint covering essential Python libraries for numerical computing, data analysis, visualisation, and introductory machine learning.

This repository documents what I practised, tested, and built while learning these tools. It is not meant to prove mastery of every library; it is a foundation-building project and a record of real progress.

---

## 🎯 Sprint Goals

This sprint focuses on learning how Python is used to:

- Work efficiently with numerical data and multi-dimensional arrays.
- Load, clean, explore, and analyse tabular datasets.
- Create clear visualisations from data.
- Understand tensors, automatic differentiation, and a basic machine-learning training workflow.
- Build small practical exercises instead of only reading documentation.

---

## 📚 Libraries Covered

### NumPy — Numerical Computing

NumPy is used for working with efficient multi-dimensional arrays and numerical operations.

Topics practised:

- Array creation and properties: `shape`, `size`, `ndim`, and `dtype`
- Indexing, slicing, and boolean filtering
- Reshaping, flattening, and transposing arrays
- Element-wise arithmetic
- Aggregation operations: `sum()`, `mean()`, `min()`, and `max()`
- Axis-based operations
- Broadcasting concepts
- Student-marks mini analysis

**Mini task:** Analysed student marks using arrays, calculated summary statistics, and filtered data based on conditions.

> NumPy broadcasting allows arithmetic between arrays with compatible shapes, treating smaller arrays as if they are expanded across the larger array where the shape rules allow it. [1719]

---

### Pandas — Data Analysis

Pandas is used for working with structured and tabular data through Series and DataFrames.

Topics practised:

- Creating and working with `Series` and `DataFrame` objects
- Loading CSV files with `read_csv()`
- Exporting data using `to_csv()`
- Inspecting datasets with `head()`, `info()`, `describe()`, and `shape`
- Selecting rows and columns
- Filtering and sorting data
- Detecting, filling, and removing missing values
- Grouping data with `groupby()`
- Aggregation operations such as `sum()`, `mean()`, and `count()`
- Sales-data analysis and cleaned-dataset export

**Mini task:** Cleaned a sales dataset, performed basic analysis, grouped records for summary statistics, and exported a cleaned CSV file.

> In Pandas, `groupby()` follows a split-apply-combine approach: data is grouped by one or more keys, a function is applied, and the results are combined. [1709][1710]

---

### Matplotlib — Data Visualisation

Matplotlib is used to turn data into readable charts and visual explanations.

Topics practised:

- Line charts
- Bar charts
- Scatter plots
- Histograms
- Labels, titles, legends, and grid lines
- Figure size and layout adjustments
- Saving charts as image files

**Mini task:** Created visualisations from sample and analysed data, then saved them as reusable image files.

---

### PyTorch — Introductory Deep Learning

PyTorch is used for tensor computation and machine-learning workflows.

Topics practised:

- Tensor creation and basic tensor operations
- Tensor shapes, dimensions, and data types
- Indexing and slicing tensors
- Converting between NumPy arrays and PyTorch tensors
- CPU and GPU basics
- Automatic differentiation with Autograd
- Gradients and `requires_grad`
- Loss functions and optimizers
- Basic training loops
- Linear-regression mini task

**Mini task:** Built a small linear-regression workflow using tensors, a loss function, an optimizer, and a training loop.

> PyTorch’s Autograd system computes gradients for tensors when `requires_grad=True`, which is central to optimisation during model training. [1708]

---

## 🛠️ Projects and Exercises

| Library | Hands-On Exercise |
|---|---|
| NumPy | Student-marks analysis using arrays, aggregation, and filtering |
| Pandas | Sales-data analysis, missing-value handling, grouping, and CSV export |
| Matplotlib | Line, bar, scatter, and histogram visualisations |
| PyTorch | Tensor practice and a basic linear-regression training task |

---

## 🧠 Key Learning Outcomes

After completing this sprint, I gained hands-on exposure to:

- Representing and transforming numerical data with NumPy arrays.
- Loading, cleaning, filtering, grouping, and exporting tabular data with Pandas.
- Creating basic charts with Matplotlib.
- Working with tensors and understanding the role of gradients in PyTorch.
- Following the basic machine-learning loop:

```text
Data → Model → Prediction → Loss → Gradient → Optimizer Update → Repeat
```

- Writing small data-focused Python programs and documenting the results.

---

## 📌 Learning Principles

- Learn concepts by writing and running code.
- Test examples with different values and datasets.
- Keep notes in simple language.
- Build small exercises before attempting bigger projects.
- Do not claim mastery after a short sprint.
- Return to these libraries later through real projects.
- Commit meaningful work, notes, fixes, and improvements—not empty changes.

---

## 🚀 Next Steps

- Strengthen Python fundamentals: functions, files, OOP, and error handling.
- Use NumPy and Pandas in larger data-analysis projects.
- Build a small dashboard or reporting project with real datasets.
- Learn data cleaning and exploratory data analysis in more depth.
- Explore scikit-learn for classical machine learning.
- Return to PyTorch after strengthening linear algebra, calculus, Python, and machine-learning fundamentals.
- Apply these libraries to future CSE, automation, data, and cybersecurity-related projects.

---

## Note

This repository records a short learning sprint, not complete expertise in data science or deep learning.

The purpose is to create a practical foundation: learn the basic tools, write real code, understand the workflow, and return later with stronger mathematics and programming knowledge.

> **Real practice over passive watching. Understanding over copying. Consistency over perfection.**
