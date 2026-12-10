"""
Generate clean, human-made, black-and-white publication figures for the NITW major project report.
Pure monochrome / grayscale, no colors, high DPI (300 dpi), serif / Times New Roman fonts.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import os

os.makedirs(r'D:\Carbonseq\report_figures_bw', exist_ok=True)
out_dir = r'D:\Carbonseq\report_figures_bw'

# Set global rcParams for clean academic printout
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman', 'DejaVu Serif', 'Times']
plt.rcParams['font.size'] = 10
plt.rcParams['axes.linewidth'] = 1.0
plt.rcParams['axes.edgecolor'] = 'black'
plt.rcParams['xtick.color'] = 'black'
plt.rcParams['ytick.color'] = 'black'
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'

# ==============================================================================
# FIGURE 1: System Architecture Diagram (Pure Black & White Flowchart)
# ==============================================================================
def make_architecture_diagram():
    fig, ax = plt.subplots(figsize=(7.2, 8.5), dpi=300)
    ax.axis('off')

    # Helper function for drawing boxes
    def draw_box(x, y, w, h, title, subtitle="", is_stage=False, fill_color='white'):
        lw = 1.8 if is_stage else 1.0
        rect = plt.Rectangle((x, y), w, h, facecolor=fill_color, edgecolor='black',
                             linewidth=lw, linestyle='-' if not is_stage else '--', zorder=2)
        ax.add_patch(rect)
        if is_stage:
            ax.text(x + 0.02, y + h - 0.025, title, fontsize=10.5, fontweight='bold',
                    va='top', ha='left', color='black')
        else:
            if subtitle:
                ax.text(x + w/2, y + h*0.62, title, fontsize=9.5, fontweight='bold',
                        va='center', ha='center', color='black')
                ax.text(x + w/2, y + h*0.30, subtitle, fontsize=8.0, fontstyle='italic',
                        va='center', ha='center', color='black')
            else:
                ax.text(x + w/2, y + h/2, title, fontsize=9.0, fontweight='bold',
                        va='center', ha='center', color='black')

    def draw_arrow(x1, y1, x2, y2, label=""):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(facecolor='black', edgecolor='black', width=1.0,
                                    headwidth=5.5, headlength=6.0, shrink=0.0), zorder=3)
        if label:
            ax.text((x1+x2)/2 + 0.015, (y1+y2)/2, label, fontsize=8, va='center', ha='left')

    # STAGE 1: Data Acquisition
    draw_box(0.04, 0.77, 0.92, 0.21, "Stage 1: Multi-Modal Spatiotemporal Sensing (NEON OSBS)", is_stage=True)
    draw_box(0.07, 0.865, 0.86, 0.055, "Multi-Temporal Airborne Campaigns (Epoch 1: 2016, Epoch 2: 2021)")
    draw_box(0.07, 0.785, 0.26, 0.065, "10 cm Aerial RGB", "High-res orthomosaics")
    draw_box(0.37, 0.785, 0.26, 0.065, "1 m LiDAR Point Cloud", "Canopy Height Model (CHM)")
    draw_box(0.67, 0.785, 0.26, 0.065, "Imaging Spectrometer", "5 VIs (NDVI, EVI, ARVI...)")

    draw_arrow(0.50, 0.865, 0.20, 0.85)
    draw_arrow(0.50, 0.865, 0.50, 0.85)
    draw_arrow(0.50, 0.865, 0.80, 0.85)

    # Down arrow to Stage 2
    draw_arrow(0.20, 0.785, 0.20, 0.73)
    draw_arrow(0.50, 0.785, 0.50, 0.73)

    # STAGE 2: Crown Delineation & Temporal Tracking
    draw_box(0.04, 0.51, 0.92, 0.22, "Stage 2: Persistent Crown Delineation & Tree Tracking (Objective 1)", is_stage=True)
    draw_box(0.07, 0.63, 0.40, 0.065, "DeepForest RetinaNet", "RGB Crown Detection (R²=0.74)")
    draw_box(0.53, 0.63, 0.40, 0.065, "Dalponte Region-Growing", "LiDAR CHM Segmentation (R²=0.57)")
    draw_box(0.18, 0.53, 0.64, 0.065, "Spatiotemporal Association & Stem Spatial Join", "193 Repeat-Measured Field-Tagged Trees (2016 ↔ 2021)")

    draw_arrow(0.27, 0.63, 0.35, 0.595)
    draw_arrow(0.73, 0.63, 0.65, 0.595)

    # Down arrow to Stage 3
    draw_arrow(0.50, 0.53, 0.50, 0.47)

    # STAGE 3: Direct Dynamic Carbon Modeling
    draw_box(0.04, 0.24, 0.92, 0.23, "Stage 3: Direct Dynamic Carbon Modeling (Objectives 2 & 3)", is_stage=True)
    draw_box(0.15, 0.38, 0.70, 0.055, "Feature Extraction: Height Change (ΔH), Baseline Size (H_2016), Species")
    draw_box(0.07, 0.27, 0.40, 0.08, "Direct Dynamic Model (Ours)", "Ridge / RF (R² = 0.141, ρ = 0.471)\nPredicts % ΔBiomass directly")
    draw_box(0.53, 0.27, 0.40, 0.08, "Indirect Differencing (Baseline)", "Independent B̂_2021 − B̂_2016\nCatastrophic failure (RF R² = −3.482)")

    draw_arrow(0.50, 0.38, 0.27, 0.35)
    draw_arrow(0.50, 0.38, 0.73, 0.35)

    # Down arrow to Stage 4
    draw_arrow(0.27, 0.27, 0.27, 0.20)
    draw_arrow(0.73, 0.27, 0.73, 0.20)

    # STAGE 4: Error Propagation & Uncertainty
    draw_box(0.04, 0.02, 0.92, 0.18, "Stage 4: Systematic Perturbation Stress-Testing & Attribution (Objective 4)", is_stage=True)
    draw_box(0.07, 0.05, 0.86, 0.06, "Operational Perturbations: Flight Bias (0–2 m), Height Noise (0–2 m SD), Mismatch (0–40%)")
    draw_box(0.07, 0.12, 0.86, 0.05, "Multi-Modal Feature Attribution (S0–S4): Height Change Dominates (ρ=0.68)")

    draw_arrow(0.50, 0.12, 0.50, 0.11)

    fig.tight_layout()
    fig_path = os.path.join(out_dir, 'fig3_1_architecture_bw.png')
    fig.savefig(fig_path, dpi=300, bbox_inches='tight')
    plt.close(fig)
    print("Saved:", fig_path)

# ==============================================================================
# FIGURE 2: Direct vs Indirect Performance (B&W Bar Chart)
# ==============================================================================
def make_direct_vs_indirect_plot():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.4), dpi=300)

    models = ['Direct\nRidge', 'Direct\nRF', 'Indirect\nRidge', 'Mean\nBaseline', 'Indirect\nRF']
    r2_vals = [0.141, 0.104, 0.090, -0.125, -3.482]
    rho_vals = [0.471, 0.450, 0.494, -0.460, 0.190]

    # Subplot 1: R²
    x = np.arange(len(models))
    hatches = ['', '///', '...', 'xxx', '\\\\\\']
    colors = ['#ffffff', '#e0e0e0', '#ffffff', '#cccccc', '#999999']

    bars1 = ax1.bar(x, r2_vals, color=colors, edgecolor='black', linewidth=1.1, hatch=hatches, width=0.65)
    ax1.axhline(0, color='black', linewidth=0.8, linestyle='-')
    ax1.set_ylabel('Explained Variance ($R^2$)', fontweight='bold', fontsize=10)
    ax1.set_xticks(x)
    ax1.set_xticklabels(models, fontsize=9)
    ax1.set_ylim(-3.8, 0.35)
    ax1.grid(axis='y', linestyle=':', color='gray', alpha=0.6)
    ax1.set_title('(a) Cross-Validated $R^2$', fontsize=10.5, fontweight='bold')

    for bar, val in zip(bars1, r2_vals):
        y_pos = val + 0.08 if val >= 0 else val - 0.28
        ax1.text(bar.get_x() + bar.get_width()/2, y_pos, f'{val:+.3f}' if val < 0 else f'{val:.3f}',
                 ha='center', va='bottom' if val < 0 else 'top', fontsize=8.0, fontweight='bold')

    # Subplot 2: Spearman rho
    bars2 = ax2.bar(x, rho_vals, color=colors, edgecolor='black', linewidth=1.1, hatch=hatches, width=0.65)
    ax2.axhline(0, color='black', linewidth=0.8, linestyle='-')
    ax2.set_ylabel('Spearman Rank Correlation ($\\rho$)', fontweight='bold', fontsize=10)
    ax2.set_xticks(x)
    ax2.set_xticklabels(models, fontsize=9)
    ax2.set_ylim(-0.6, 0.65)
    ax2.grid(axis='y', linestyle=':', color='gray', alpha=0.6)
    ax2.set_title('(b) Rank Correlation ($\\rho$)', fontsize=10.5, fontweight='bold')

    for bar, val in zip(bars2, rho_vals):
        y_pos = val + 0.03 if val >= 0 else val - 0.09
        ax2.text(bar.get_x() + bar.get_width()/2, y_pos, f'{val:+.3f}' if val < 0 else f'{val:.3f}',
                 ha='center', va='bottom' if val < 0 else 'top', fontsize=8.0, fontweight='bold')

    fig.tight_layout()
    fig_path = os.path.join(out_dir, 'fig4_1_direct_vs_indirect_bw.png')
    fig.savefig(fig_path, dpi=300, bbox_inches='tight')
    plt.close(fig)
    print("Saved:", fig_path)

# ==============================================================================
# FIGURE 3: Operational Perturbation Degradation Profiles (3-panel B&W Line Plot)
# ==============================================================================
def make_perturbation_plot():
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(7.2, 2.8), dpi=300)

    # 1. Flight bias
    bias = [0.0, 0.25, 0.5, 1.0, 2.0]
    dir_bias_r2 = [0.141, 0.139, 0.135, 0.120, 0.065]
    ind_bias_r2 = [0.090, 0.115, 0.101, -0.048, -0.815]

    ax1.plot(bias, dir_bias_r2, 'ko-', label='Direct Ridge', linewidth=1.4, markersize=5)
    ax1.plot(bias, ind_bias_r2, 'ks--', label='Indirect Ridge', linewidth=1.4, markersize=5, fillstyle='none')
    ax1.axhline(0, color='gray', linestyle=':', linewidth=0.8)
    ax1.set_xlabel('Flight Bias $\\delta$ (m)', fontsize=9.5)
    ax1.set_ylabel('Cross-Validated $R^2$', fontsize=9.5, fontweight='bold')
    ax1.set_title('(a) Systematic Flight Bias', fontsize=9.5, fontweight='bold')
    ax1.set_ylim(-0.95, 0.25)
    ax1.grid(True, linestyle=':', color='lightgray')
    ax1.legend(loc='lower left', fontsize=7.5, frameon=True, edgecolor='black')

    # 2. Random height noise
    noise = [0.0, 0.25, 0.5, 1.0, 2.0]
    dir_noise_r2 = [0.141, 0.138, 0.134, 0.118, 0.064]
    ind_noise_r2 = [0.090, 0.054, -0.021, -0.265, -0.984]

    ax2.plot(noise, dir_noise_r2, 'ko-', label='Direct Ridge', linewidth=1.4, markersize=5)
    ax2.plot(noise, ind_noise_r2, 'ks--', label='Indirect Ridge', linewidth=1.4, markersize=5, fillstyle='none')
    ax2.axhline(0, color='gray', linestyle=':', linewidth=0.8)
    ax2.set_xlabel('Height Noise $\\sigma$ (m)', fontsize=9.5)
    ax2.set_title('(b) Random Height Noise', fontsize=9.5, fontweight='bold')
    ax2.set_ylim(-1.1, 0.25)
    ax2.grid(True, linestyle=':', color='lightgray')

    # 3. Matching mismatch
    mismatch = [0, 5, 10, 20, 40]
    dir_mis_r2 = [0.141, 0.134, 0.104, 0.068, -0.024]
    ind_mis_r2 = [0.090, 0.001, -0.207, -0.404, -0.986]

    ax3.plot(mismatch, dir_mis_r2, 'ko-', label='Direct Ridge', linewidth=1.4, markersize=5)
    ax3.plot(mismatch, ind_mis_r2, 'ks--', label='Indirect Ridge', linewidth=1.4, markersize=5, fillstyle='none')
    ax3.axhline(0, color='gray', linestyle=':', linewidth=0.8)
    ax3.set_xlabel('Mismatch Rate $p$ (%)', fontsize=9.5)
    ax3.set_title('(c) Temporal Mismatch', fontsize=9.5, fontweight='bold')
    ax3.set_ylim(-1.1, 0.25)
    ax3.grid(True, linestyle=':', color='lightgray')

    fig.tight_layout()
    fig_path = os.path.join(out_dir, 'fig4_2_perturbations_bw.png')
    fig.savefig(fig_path, dpi=300, bbox_inches='tight')
    plt.close(fig)
    print("Saved:", fig_path)

# ==============================================================================
# FIGURE 4: Multi-Modal Feature Attribution (Horizontal B&W Bar Chart)
# ==============================================================================
def make_attribution_plot():
    fig, ax = plt.subplots(figsize=(7.0, 3.0), dpi=300)

    sets = [
        'S4: All Features\n(Height + Crown + VIs)',
        'S3: Combined Structural\n(Height + Crown Shape)',
        'S2: Spectral VIs Only\n(ΔNDVI, ΔEVI, ΔPRI...)',
        'S1: Crown Shape Only\n(ΔCD, ΔCA, CD_2016)',
        'S0: Height Change Only\n(ΔH_max, H_mean, Species)'
    ]
    ridge_rho = [0.65, 0.65, -0.12, 0.64, 0.68]
    rf_rho = [0.63, 0.57, -0.10, 0.58, 0.61]

    y = np.arange(len(sets))
    height = 0.35

    rects1 = ax.barh(y + height/2, ridge_rho, height, label='Ridge Regression',
                     color='#ffffff', edgecolor='black', hatch='', linewidth=1.1)
    rects2 = ax.barh(y - height/2, rf_rho, height, label='Random Forest',
                     color='#d0d0d0', edgecolor='black', hatch='///', linewidth=1.1)

    ax.axvline(0, color='black', linewidth=0.9, linestyle='-')
    ax.set_xlabel('Spearman Rank Correlation ($\\rho$) with Field-Measured $\\Delta$Biomass',
                  fontsize=9.5, fontweight='bold')
    ax.set_yticks(y)
    ax.set_yticklabels(sets, fontsize=8.5)
    ax.set_xlim(-0.25, 0.85)
    ax.grid(axis='x', linestyle=':', color='gray', alpha=0.6)
    ax.legend(loc='lower right', fontsize=8.5, frameon=True, edgecolor='black')

    # Values on bars
    for rect in rects1:
        w = rect.get_width()
        x_pos = w + 0.02 if w >= 0 else w - 0.07
        ax.text(x_pos, rect.get_y() + rect.get_height()/2, f'{w:.2f}',
                ha='left' if w >= 0 else 'right', va='center', fontsize=7.5, fontweight='bold')

    for rect in rects2:
        w = rect.get_width()
        x_pos = w + 0.02 if w >= 0 else w - 0.07
        ax.text(x_pos, rect.get_y() + rect.get_height()/2, f'{w:.2f}',
                ha='left' if w >= 0 else 'right', va='center', fontsize=7.5)

    fig.tight_layout()
    fig_path = os.path.join(out_dir, 'fig4_3_attribution_bw.png')
    fig.savefig(fig_path, dpi=300, bbox_inches='tight')
    plt.close(fig)
    print("Saved:", fig_path)

if __name__ == '__main__':
    make_architecture_diagram()
    make_direct_vs_indirect_plot()
    make_perturbation_plot()
    make_attribution_plot()
    print("All B&W figures generated successfully.")
