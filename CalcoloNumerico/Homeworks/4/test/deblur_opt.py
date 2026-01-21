from ProblemiInversi import operators, utilities, solvers
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import os
import concurrent.futures
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim
import pandas as pd

# Ottimizzazione parametri ricerca
SEARCH_KMAX = 40  # Iterazioni ridotte durante la ricerca del lambda
FINAL_KMAX = 150  # Iterazioni complete per la ricostruzione finale

plt.rcParams.update({"font.size": 10})

os.environ["QT_QPA_PLATFORMTHEME"] = "fusion"
os.environ["QT_STYLE_OVERRIDE"] = ""


def init_worker(A_instance):
    global A_global
    A_global = A_instance


def solve_tikhonov_search(lmbda, y_delta, x0):
    L = operators.Identity()
    solver = solvers.CGLS(A_global, L=L, lmbda=lmbda)
    return solver.solve(y_delta, x0, kmax=SEARCH_KMAX, tolf=1e-6, tolx=1e-5)


def solve_tv_search(lmbda, y_delta, x0, img_shape):
    solver = solvers.ChambollePockTpV(A_global, img_shape=img_shape)
    return solver(y_delta, lmbda=lmbda, x0=x0, maxit=SEARCH_KMAX, verbose=False)


def compute_metrics(target, reconstruction):
    er = np.linalg.norm(target - reconstruction) / np.linalg.norm(target)
    p = psnr(target, reconstruction, data_range=target.max() - target.min())
    s = ssim(target, reconstruction, data_range=target.max() - target.min())
    return er, p, s


def run_analysis(x, kernel_k, kernel_sigma, noise_level, label, do_plots=True):
    # print(f"\nAnalisi Scenario: {label} (Rumore: {noise_level}, Sigma: {kernel_sigma})")

    kernel = utilities.gaussian2d_kernel(k=kernel_k, sigma=kernel_sigma)
    A = operators.ConvolutionOperator(kernel)
    y = A(x)
    noise = utilities.gaussian_noise(y, noise_level=noise_level)
    y_delta = y + noise
    norm_delta = np.linalg.norm(noise.flatten())
    x0 = np.zeros_like(x)

    metrics = {}

    # print("  Calcolo soluzione Naive...")
    L = operators.Identity()
    cgls_solver = solvers.CGLS(A, L=L, lmbda=0.0)
    x_naive, hist_naive = cgls_solver.solve(
        y_delta, x0, kmax=FINAL_KMAX, tolf=1e-6, tolx=1e-5, x_true=x
    )

    er, p, s = compute_metrics(x, x_naive)
    metrics["Naive"] = {"ER": er, "PSNR": p, "SSIM": s}

    # print("  Calcolo soluzioni Tikhonov (Ricerca su Griglia)...")
    lambda_grid_dp = np.logspace(-8, 3, 30)

    nu_DP = 1.01
    target_residual = nu_DP * norm_delta

    with concurrent.futures.ProcessPoolExecutor(
        initializer=init_worker, initargs=(A,)
    ) as executor:
        futures = {
            executor.submit(solve_tikhonov_search, l, y_delta, x0): l
            for l in lambda_grid_dp
        }
        results_dp = {}
        for future in concurrent.futures.as_completed(futures):
            results_dp[futures[future]] = future.result()

    sorted_lambdas_dp = sorted(results_dp.keys())
    residuals = [
        np.linalg.norm((A(results_dp[l]) - y_delta).flatten())
        for l in sorted_lambdas_dp
    ]

    idx_dp = np.argmin([abs(r - target_residual) for r in residuals])
    lambda_DP = sorted_lambdas_dp[idx_dp]
    x_tik_dp = results_dp[lambda_DP]

    er, p, s = compute_metrics(x, x_tik_dp)
    metrics["Tikhonov_DP"] = {"ER": er, "PSNR": p, "SSIM": s, "lambda": lambda_DP}

    lambda_grid_tik = np.logspace(-6, 2, 20)
    errors_abs_tik = []

    with concurrent.futures.ProcessPoolExecutor(
        initializer=init_worker, initargs=(A,)
    ) as executor:
        futures = {
            executor.submit(solve_tikhonov_search, l, y_delta, x0): l
            for l in lambda_grid_tik
        }
        results_tik = {}
        for future in concurrent.futures.as_completed(futures):
            results_tik[futures[future]] = future.result()

    sorted_lambdas_tik = sorted(results_tik.keys())
    errors_abs_tik = [
        np.linalg.norm((results_tik[l] - x).flatten()) for l in sorted_lambdas_tik
    ]

    lambda_Tik_GT = sorted_lambdas_tik[np.argmin(errors_abs_tik)]

    cgls_solver_tik = solvers.CGLS(A, L=L, lmbda=lambda_Tik_GT)
    x_tik_gt, hist_tik = cgls_solver_tik.solve(
        y_delta, x0, kmax=FINAL_KMAX, tolf=1e-6, tolx=1e-5, x_true=x
    )

    er, p, s = compute_metrics(x, x_tik_gt)
    metrics["Tikhonov_GT"] = {"ER": er, "PSNR": p, "SSIM": s, "lambda": lambda_Tik_GT}

    # print("  Calcolo soluzione TV (Ricerca su Griglia - potrebbe richiedere tempo)...")
    lambda_grid_tv = np.logspace(-4, 0, 8)

    with concurrent.futures.ProcessPoolExecutor(
        initializer=init_worker, initargs=(A,)
    ) as executor:
        futures = {
            executor.submit(solve_tv_search, l, y_delta, x0, x.shape): l
            for l in lambda_grid_tv
        }
        results_tv = {}
        for future in concurrent.futures.as_completed(futures):
            results_tv[futures[future]] = future.result()

    sorted_lambdas_tv = sorted(results_tv.keys())
    errors_abs_tv = [
        np.linalg.norm((results_tv[l] - x).flatten()) for l in sorted_lambdas_tv
    ]

    lambda_TV_GT = sorted_lambdas_tv[np.argmin(errors_abs_tv)]

    gd_tv_solver = solvers.ChambollePockTpV(A, img_shape=x.shape)
    x_tv, _, hist_tv_err = gd_tv_solver(
        y_delta,
        lmbda=lambda_TV_GT,
        x0=x0,
        x_true=x,
        maxit=200,
        verbose=False,
        return_obj=True,
    )

    er, p, s = compute_metrics(x, x_tv)
    metrics["TV_GT"] = {"ER": er, "PSNR": p, "SSIM": s, "lambda": lambda_TV_GT}

    if False: # do_plots:
        fig = plt.figure(figsize=(18, 12))
        fig.suptitle(f"Analisi: {label}", fontsize=16)

        gs = fig.add_gridspec(3, 4)

        ax_orig = fig.add_subplot(gs[0, 0])
        ax_orig.imshow(x, cmap="gray")
        ax_orig.set_title("Originale")
        ax_orig.axis("off")

        ax_blur = fig.add_subplot(gs[0, 1])
        ax_blur.imshow(y_delta, cmap="gray")
        ax_blur.set_title(f"Corrotta (Rumore {noise_level:.2f})")
        ax_blur.axis("off")

        ax_naive = fig.add_subplot(gs[0, 2])
        ax_naive.imshow(x_naive, cmap="gray")
        ax_naive.set_title(f"Naive\nER={metrics['Naive']['ER']:.3f}")
        ax_naive.axis("off")

        ax_tik = fig.add_subplot(gs[0, 3])
        ax_tik.imshow(x_tik_gt, cmap="gray")
        ax_tik.set_title(f"Tikhonov (GT)\nER={metrics['Tikhonov_GT']['ER']:.3f}")
        ax_tik.axis("off")

        ax_tv = fig.add_subplot(gs[1, 0])
        ax_tv.imshow(x_tv, cmap="gray")
        ax_tv.set_title(f"Total Variation (GT)\nER={metrics['TV_GT']['ER']:.3f}")
        ax_tv.axis("off")

        ax_tik_g = fig.add_subplot(gs[1, 1])
        ax_tik_g.loglog(sorted_lambdas_tik, errors_abs_tik, "b-o", label="Errore")
        ax_tik_g.scatter(
            [lambda_Tik_GT], [min(errors_abs_tik)], c="r", s=100, label="Minimo"
        )
        ax_tik_g.set_title(r"Ricerca $\lambda$ Tikhonov (GT)"),
        ax_tik_g.set_xlabel(r"$\lambda$")
        ax_tik_g.set_ylabel("Errore Assoluto")
        ax_tik_g.grid(True, which="both", ls="-")
        ax_tik_g.legend()

        ax_dp_g = fig.add_subplot(gs[1, 2])
        ax_dp_g.loglog(sorted_lambdas_dp, residuals, "g-o", label="Residuo")
        ax_dp_g.axhline(target_residual, color="r", linestyle="--", label="Target")
        ax_dp_g.scatter(
            [lambda_DP], [residuals[idx_dp]], c="orange", s=100, label="Scelto"
        )
        ax_dp_g.set_title(r"Ricerca $\lambda$ Tikhonov (DP)")
        ax_dp_g.set_xlabel(r"$\lambda$")
        ax_dp_g.set_ylabel("Residuo")
        ax_dp_g.grid(True, which="both", ls="-")
        ax_dp_g.legend()

        ax_tv_g = fig.add_subplot(gs[1, 3])
        ax_tv_g.loglog(sorted_lambdas_tv, errors_abs_tv, "m-o", label="Errore")
        ax_tv_g.scatter(
            [lambda_TV_GT], [min(errors_abs_tv)], c="r", s=100, label="Minimo"
        )
        ax_tv_g.set_title(r"Ricerca $\lambda$ TV (GT)")
        ax_tv_g.set_xlabel(r"$\lambda$")
        ax_tv_g.set_ylabel("Errore Assoluto")
        ax_tv_g.grid(True, which="both", ls="-")
        ax_tv_g.legend()

        ax_conv = fig.add_subplot(gs[2, :])
        ax_conv.plot(hist_naive, label="Naive (CGLS)", alpha=0.7)
        ax_conv.plot(
            hist_tik, label=f"Tikhonov GT ($\\lambda$={lambda_Tik_GT:.1e})", linewidth=2
        )
        ax_conv.plot(
            hist_tv_err, label=f"TV GT ($\\lambda$={lambda_TV_GT:.1e})", linewidth=2
        )
        ax_conv.set_title("Errore Relativo vs Iterazioni")
        ax_conv.set_xlabel("Iterazione")
        ax_conv.set_ylabel("Errore Relativo")
        ax_conv.set_yscale("log")
        ax_conv.grid(True)
        ax_conv.legend()

        plt.tight_layout()

    return metrics


if __name__ == "__main__":
    try:
        x = np.array(Image.open("train.jpg").convert("L"), dtype=np.float32) / 255.0
    except FileNotFoundError:
        print(
            "Errore: 'train.jpg' non trovato. Assicurati che sia nella directory corrente."
        )
        exit(1)

    all_results = []

    metrics_base = run_analysis(
        x, kernel_k=11, kernel_sigma=3.5, noise_level=0.05, label="Scenario Base"
    )
    for method, res in metrics_base.items():
        res["Scenario"] = "Base (N=0.05, S=3.5)"
        res["Metodo"] = method
        all_results.append(res)

    scenari = [
        {
            "psf_k": 11,
            "psf_sig": 1.5,
            "noise": 0.02,
            "label": "Rumore Basso / PSF Piccola",
        },
        {
            "psf_k": 15,
            "psf_sig": 5.0,
            "noise": 0.10,
            "label": "Rumore Alto / PSF Grande",
        },
    ]

    for sc in scenari:
        metrics_sc = run_analysis(
            x,
            kernel_k=sc["psf_k"],
            kernel_sigma=sc["psf_sig"],
            noise_level=sc["noise"],
            label=sc["label"],
            do_plots=True,
        )
        for method, res in metrics_sc.items():
            res["Scenario"] = sc["label"]
            res["Metodo"] = method
            all_results.append(res)

    df = pd.DataFrame(all_results)
    cols = ["Scenario", "Metodo", "ER", "PSNR", "SSIM", "lambda"]
    df = df[cols]

    # print("\n" + "=" * 80)
    # print("RIEPILOGO FINALE DEI RISULTATI")
    # print("=" * 80)
    # print(df.to_string(index=False))
    # print("=" * 80)

    # plt.show()
