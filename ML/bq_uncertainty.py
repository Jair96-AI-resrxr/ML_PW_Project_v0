from pathlib import Path
import csv
import random

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from Parameters import theta_experiments, tolerance, SEED
from LoadData import yrefFEM
from InitialObservations import InitialData
from GPPosterior import MyGP_pos
from BayesianCuadrature import PosteriorAvg
from AcquisitionFunction import Acquisition

KERNELS = ("rbf", "matern32", "matern52")
MAX_OBSERVATIONS = 30
PLOT_ONLY = False

plt.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'Times', 'DejaVu Serif'],
    'mathtext.fontset': 'dejavuserif',
    'font.size': 9,
    'axes.titlesize': 10,
    'axes.labelsize': 9,
    'xtick.labelsize': 8,
    'ytick.labelsize': 8,
    'axes.linewidth': 0.9,
    'savefig.facecolor': 'white',
})

LENGTHSCALE_STYLES = [
    dict(color='#e24a33', marker='s', linewidth=0.9, markersize=3.5, markerfacecolor='none'),
    dict(color='#348abd', marker='o', linewidth=0.9, markersize=3.5, markerfacecolor='none'),
    dict(color='#55a868', marker='^', linewidth=0.9, markersize=3.5, markerfacecolor='none'),
    dict(color='#8172b3', marker='d', linewidth=0.9, markersize=3.5, markerfacecolor='none'),
    dict(color='#e69f00', marker='x', linewidth=0.9, markersize=3.5),
]


def theta_label(index, theta):
    return rf'$l_{{{index+1}}} = {float(theta[1]):.1f}$'


def run_one_setting(kernel, theta):
    random.seed(SEED)
    x_star, y_star, x, y, observed = InitialData()
    x_star = np.asarray(x_star, dtype=float)
    y_star = np.asarray(y_star, dtype=float)
    x = np.asarray(x, dtype=float).reshape(-1, 2)
    y = np.asarray(y, dtype=float)
    observed = np.asarray(observed, dtype=int)

    history = []
    stop_reason = 'max_observations'

    while len(y) <= MAX_OBSERVATIONS:
        gp_mean, gp_covariance = MyGP_pos(kernel, x, y, x_star, theta)
        mean_bq, var_bq, integration_weights = PosteriorAvg(gp_mean, gp_covariance)

        bq_std = float(np.sqrt(max(float(var_bq), 0.0)))
        actual_error = float(abs(float(mean_bq) - yrefFEM))
        history.append((len(y), float(mean_bq), bq_std, actual_error))

        if bq_std <= tolerance:
            stop_reason = 'tolerance'
            break
        if len(y) >= MAX_OBSERVATIONS:
            stop_reason = 'max_observations'
            break

        next_node = int(Acquisition(integration_weights, gp_covariance, observed))
        observed = np.append(observed, next_node)
        x = np.vstack((x, x_star[next_node]))
        y = np.append(y, y_star[next_node])

    return history, stop_reason


def count_std_down_error_up(history):
    count = 0
    for i in range(1, len(history)):
        prev_std = history[i-1][2]
        curr_std = history[i][2]
        prev_err = history[i-1][3]
        curr_err = history[i][3]
        if curr_std < prev_std and curr_err > prev_err:
            count += 1
    return count


def plot_kernel_results(kernel, kernel_results, output_dir):
    from matplotlib.ticker import AutoMinorLocator, MaxNLocator

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.3))

    for idx, theta in enumerate(theta_experiments):
        theta_key = float(theta[1])
        history = kernel_results[theta_key]
        n = np.array([row[0] for row in history], dtype=int)
        uncertainty = np.array([row[2] for row in history], dtype=float)
        error = np.array([row[3] for row in history], dtype=float)

        style = LENGTHSCALE_STYLES[idx].copy()
        label = theta_label(idx, theta)  

        ax1.plot(n, uncertainty, label=label, **style)
        ax2.plot(n, error, label=label, **style)

    titles = (
        r'Posterior Std of $\overline{T}$',
        r'Absolute Error of $\overline{T}$',
    )
    for ax, title in zip((ax1, ax2), titles):
        ax.set_title(title, pad=8)
        ax.set_xlabel('Number of Observations', labelpad=4)
        ax.set_ylabel('Temperature (K)', labelpad=3)
        ax.set_xlim(0, MAX_OBSERVATIONS)
        ax.set_xticks(np.arange(0, MAX_OBSERVATIONS + 1, 5))
        ax.set_ylim(bottom=0)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=10))
        ax.yaxis.set_minor_locator(AutoMinorLocator(2))
        ax.set_axisbelow(True)
        ax.grid(True, which='major', axis='both', linestyle=':',
                linewidth=0.55, color='#b7b7b7')

        ax.tick_params(axis='both', which='major', direction='in',
                       top=True, right=True, length=5, width=0.8, pad=3)
        ax.tick_params(axis='y', which='minor', direction='in',
                       right=True, length=2.5, width=0.6)
        for spine in ax.spines.values():
            spine.set_color('black')
            spine.set_linewidth(0.9)

        legend = ax.legend(
            loc='upper right', frameon=True, fancybox=False,
            framealpha=1.0, edgecolor='black', facecolor='white',
            fontsize=8, labelspacing=0.08, borderpad=0.45,
            handletextpad=0.6, handlelength=2.0, markerfirst=False,
        )
        legend.get_frame().set_linewidth(0.75)

    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.19,
                        top=0.86, wspace=0.33)
    png = output_dir / f'{kernel}_comparison_paper_style.png'
    pdf = output_dir / f'{kernel}_comparison_paper_style.pdf'
    fig.savefig(png, dpi=220)
    fig.savefig(pdf)
    plt.close(fig)
    print(f'Saved figure: {png}')


def main():
    output_dir = Path('Results') / 'bq_uncertainty_all_settings'
    output_dir.mkdir(parents=True, exist_ok=True)

    summary_rows = []

    for kernel in KERNELS:
        kernel_results = {}
        for theta in theta_experiments:
            history, stop_reason = run_one_setting(kernel, theta)
            lval = float(theta[1])
            kernel_results[lval] = history

            csv_file = output_dir / f'{kernel}_l{lval:g}.csv'
            with csv_file.open('w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([
                    'n_observations', 'bq_mean_K', 'bq_posterior_std_K',
                    'fem_mean_absolute_error_K'
                ])
                writer.writerows(history)

            final = history[-1]
            summary_rows.append([
                kernel,
                lval,
                final[0],
                final[2],
                final[3],
                count_std_down_error_up(history),
                stop_reason,
            ])

        plot_kernel_results(kernel, kernel_results, output_dir)

    summary_file = output_dir / 'all_settings_summary.csv'
    with summary_file.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            'kernel', 'lengthscale', 'final_n_observations',
            'final_bq_posterior_std_K', 'final_fem_mean_absolute_error_K',
            'n_steps_std_down_error_up', 'stop_reason'
        ])
        writer.writerows(summary_rows)

    print(f'Saved all outputs in: {output_dir}')


def replot_from_csv():
    output_dir = Path('Results') / 'bq_uncertainty_all_settings'
    for kernel in KERNELS:
        kernel_results = {}
        for theta in theta_experiments:
            lval = float(theta[1])
            csv_file = output_dir / f'{kernel}_l{lval:g}.csv'
            if not csv_file.exists():
                raise FileNotFoundError(
                    f'Missing {csv_file}. Run once with PLOT_ONLY = False first.'
                )
            with csv_file.open(newline='') as f:
                reader = csv.DictReader(f)
                history = [
                    (
                        int(row['n_observations']),
                        float(row['bq_mean_K']),
                        float(row['bq_posterior_std_K']),
                        float(row['fem_mean_absolute_error_K']),
                    )
                    for row in reader
                ]
            kernel_results[lval] = history
        plot_kernel_results(kernel, kernel_results, output_dir)
    print(f'Regenerated 3 paper-style PNG and PDF figures in: {output_dir}')


if __name__ == '__main__':
    if PLOT_ONLY:
        replot_from_csv()
    else:
        main()