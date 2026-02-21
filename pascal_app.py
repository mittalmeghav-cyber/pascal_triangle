import mystreamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import time

# Function to generate Pascal's Triangle
def generate_pascals_triangle(n: int):
    triangle = []
    for i in range(n):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i-1][j-1] + triangle[i-1][j]
        triangle.append(row)
    return triangle

# Function to plot the triangle with hexagons
def plot_triangle(triangle, highlight_row=None):
    rows = len(triangle)
    fig, ax = plt.subplots(figsize=(12, rows * 0.6))
    ax.set_aspect("equal")
    ax.axis("off")

    # Auto-fit axes based on number of rows
    ax.set_xlim(-rows, rows)
    ax.set_ylim(-rows - 1, 1)

    for i, row in enumerate(triangle):
        for j, num in enumerate(row):
            # Position in a triangular layout
            x = j - i / 2
            y = -i
            # Highlight active row
            facecolor = "#90e0ef" if (highlight_row is None or i != highlight_row) else "#ffafcc"
            hexagon = patches.RegularPolygon((x, y), numVertices=6, radius=0.45,
                                             edgecolor="black", facecolor=facecolor)
            ax.add_patch(hexagon)
            ax.text(x, y, str(num), ha="center", va="center", fontsize=10, weight="bold")

    return fig

# Streamlit App
st.title("🔺 Pascal's Triangle (Hexagon Animation)")

n = st.number_input("Enter number of rows:", min_value=1, max_value=15, value=6)

triangle = generate_pascals_triangle(n)

# Animate row by row
placeholder = st.empty()
for i in range(n):
    fig = plot_triangle(triangle[:i+1], highlight_row=i)
    placeholder.pyplot(fig)
    time.sleep(0.7)  # speed of animation



#  python -m streamlit run pascal_app.py