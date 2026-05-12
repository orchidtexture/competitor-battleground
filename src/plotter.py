import os
from typing import List
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

from schemas import PositionOutput

def plot_quadrant_chart(competitors: List[PositionOutput], output_dir: str, axis_config: dict):
    """
    Generates and saves a quadrant chart of the competitive landscape using dynamic axis labels.
    """
    if not competitors:
        print("📊 No competitors to plot. Skipping chart generation.")
        return

    print("📊 Generating competitive landscape chart...")
    
    x_label = axis_config['x_axis']['name']
    y_label = axis_config['y_axis']['name']
    q_labels = axis_config['quadrants']

    # 1. Prepare Data
    data = [c.model_dump() for c in competitors]
    df = pd.DataFrame(data)

    # 2. Setup Plot
    plt.style.use('seaborn-v0_8-whitegrid')
    fig, ax = plt.subplots(figsize=(14, 11))

    # 3. Create Scatter Plot
    scatter = ax.scatter(df['x_axis_score'], df['y_axis_score'], s=120, c=df['x_axis_score'], cmap='viridis', alpha=0.7, zorder=5)

    # 4. Add Quadrant Lines and Labels
    mid_point = 5.0
    ax.axhline(mid_point, color='grey', linestyle='--', linewidth=1)
    ax.axvline(mid_point, color='grey', linestyle='--', linewidth=1)

    quadrant_style = {'fontsize': 14, 'fontweight': 'bold', 'color': 'grey', 'alpha': 0.6}
    ax.text(mid_point / 2, mid_point / 2, q_labels['bottom_left'], ha='center', va='center', **quadrant_style)
    ax.text(mid_point * 1.5, mid_point / 2, q_labels['bottom_right'], ha='center', va='center', **quadrant_style)
    ax.text(mid_point / 2, mid_point * 1.5, q_labels['top_left'], ha='center', va='center', **quadrant_style)
    ax.text(mid_point * 1.5, mid_point * 1.5, q_labels['top_right'], ha='center', va='center', **quadrant_style)

    # 5. Annotate Points (with jitter to prevent overlapping names)
    # Group by coordinates to detect overlaps
    coord_groups = df.groupby(['x_axis_score', 'y_axis_score'])
    
    for (x, y), group in coord_groups:
        n = len(group)
        for i, (idx, row) in enumerate(group.reset_index().iterrows()):
            # Apply a small vertical offset if there are multiple companies at the same spot
            offset = 0.2 * (i - (n - 1) / 2) if n > 1 else 0.1
            ax.text(x + 0.1, y + offset, row['company_name'], fontsize=9, zorder=10, 
                    bbox=dict(facecolor='white', alpha=0.5, edgecolor='none', pad=1))

    # 6. Customize Aesthetics
    ax.set_title('Competitive Landscape', fontsize=18, fontweight='bold', pad=20)
    ax.set_xlabel(x_label, fontsize=12, labelpad=15)
    ax.set_ylabel(y_label, fontsize=12, labelpad=15)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_xticks(np.arange(0, 11, 1))
    ax.set_yticks(np.arange(0, 11, 1))
    ax.grid(True, which='both', linestyle='--', linewidth=0.5)
    fig.colorbar(scatter, ax=ax, label='Strategic Depth Score')

    # 7. Save the Plot
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📂 Created results directory: {output_dir}")

    output_path = os.path.join(output_dir, "competitive_landscape.png")
    try:
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✅ Chart saved successfully to {output_path}")
    except Exception as e:
        print(f"❌ Failed to save chart: {e}")

    plt.close(fig)