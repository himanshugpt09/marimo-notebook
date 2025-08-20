# marimo notebook
# email: 24f1002302@ds.study.iitm.ac.in

import marimo as mo
import numpy as np
import pandas as pd
import altair as alt

# Cell 1: Generate synthetic dataset
# ----------------------------------
# This dataset simulates a research experiment with variables X and Y
# Data will flow into downstream visualization and analysis cells
n = 200
X = np.linspace(0, 10, n)
noise = np.random.normal(0, 1, n)
Y = 2 * X + 3 + noise

df = pd.DataFrame({"X": X, "Y": Y})

df.head()

# Cell 2: Interactive slider for slope adjustment
# -----------------------------------------------
# The slider value will be used to dynamically change the slope in analysis
slope_slider = mo.ui.slider(0.5, 3.0, step=0.1, value=2.0, label="Adjust slope")
slope_slider

# Cell 3: Dynamic plot depending on slope_slider
# ----------------------------------------------
# This visualization depends on Cell 1 (data) and Cell 2 (slider)
# The line adjusts based on the chosen slope, demonstrating variable dependency
slope = slope_slider.value
pred_Y = slope * df["X"] + 3

df_pred = pd.DataFrame({"X": X, "Predicted Y": pred_Y})

chart = (
    alt.Chart(df).mark_circle(opacity=0.5).encode(x="X", y="Y") +
    alt.Chart(df_pred).mark_line(color="red").encode(x="X", y="Predicted Y")
)
chart.interactive()

# Cell 4: Dynamic markdown output
# -------------------------------
# Provides contextual explanation based on widget state (slope)
explanation = mo.md(f"""
### Interactive Analysis Report

- Current slope selected: **{slope:.1f}**
- True slope used in simulation: **2.0**

If the slope matches closely to 2.0, the red line fits the data well.
Otherwise, deviation shows misfit.
""")
explanation
