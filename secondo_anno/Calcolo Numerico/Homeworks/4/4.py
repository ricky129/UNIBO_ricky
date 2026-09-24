import matplotlib.pyplot as plt
import numpy as np
import os
import sys
from PIL import Image
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

from ProblemiInversi import operators, solvers, utilities

def compute_metrics(target, reconstruction):
    dr = target.max() - target.min()
    er = np.linalg.norm(target - reconstruction) / np.linalg.norm(target)
    p = psnr(target, reconstruction, data_range=dr)
    s = ssim(target, reconstruction, data_range=dr)
    return er, p, s

def run_compression():
    print("\n" + "="*60 + "\nCOMPRESSIONE SVD\n" + "="*60)
    img_path = os.path.join(BASE_DIR, "compress/parrot.jpg")
    img = np.array(Image.open(img_path).convert("L"), dtype=np.float32) / 255.0
    U, sigma, Vt = np.linalg.svd(img, full_matrices=False)
    
    p_values = [5, 20, 50, 100]
    fig, axs = plt.subplots(1, len(p_values), figsize=(20, 5))
    
    for i, p in enumerate(p_values):
        img_p = U[:, :p] @ np.diag(sigma[:p]) @ Vt[:p, :]
        err = np.linalg.norm(img - img_p) / np.linalg.norm(img)
        print(f"p={p:3d}, Errore: {err:.4f}")
        axs[i].imshow(np.clip(img_p, 0, 1), cmap='gray')
        axs[i].set_title(f"Rank {p} (Err: {err:.2f})")
        axs[i].axis('off')
    plt.suptitle("Compressione SVD")
    plt.show()

def run_deblur_scenario(name, x, k, sigma, noise_level):
    print(f"\nAnalisi Scenario: {name} (Rumore: {noise_level}, Sigma: {sigma})")
    
    kernel = utilities.gaussian2d_kernel(k=k, sigma=sigma)
    A = operators.ConvolutionOperator(kernel)
    
    np.random.seed(42) 
    y = A(x)
    y_delta = y + utilities.gaussian_noise(y, noise_level=noise_level)
    
    print("  Calcolo soluzione Naive...")
    x_naive, err_naive = solvers.CGLS(A).solve(y_delta, np.zeros_like(x), kmax=150, x_true=x)
    
    print("  Calcolo soluzioni Tikhonov...")
    lambdas_tik = np.logspace(-6, 2, 25)
    errs_tik = []
    res_tik = []
    for l in lambdas_tik:
        sol = solvers.CGLS(A, lmbda=l).solve(y_delta, np.zeros_like(x), kmax=100)
        errs_tik.append(np.linalg.norm(sol - x))
        res_tik.append(np.linalg.norm(A(sol) - y_delta))
    
    l_tik_gt = lambdas_tik[np.argmin(errs_tik)]
    x_tik_gt, err_tik_gt = solvers.CGLS(A, lmbda=l_tik_gt).solve(y_delta, np.zeros_like(x), kmax=150, x_true=x)
    
    noise_norm = np.linalg.norm(y_delta - y)
    target_res = 1.1 * noise_norm
    idx_dp = np.argmin(np.abs(np.array(res_tik) - target_res))
    l_tik_dp = lambdas_tik[idx_dp]
    x_tik_dp = solvers.CGLS(A, lmbda=l_tik_dp).solve(y_delta, np.zeros_like(x), kmax=150)
    
    print("  Calcolo soluzione TV...")
    lambdas_tv = np.logspace(-4, 0, 8)
    errs_tv = []
    for l in lambdas_tv:
        sol = solvers.ChambollePockTpV(A, img_shape=x.shape)(y_delta, lmbda=l, maxit=50)
        errs_tv.append(np.linalg.norm(sol - x))
    
    l_tv_gt = lambdas_tv[np.argmin(errs_tv)]
    x_tv_gt, _, err_tv_gt = solvers.ChambollePockTpV(A, img_shape=x.shape)(y_delta, lmbda=l_tv_gt, maxit=200, return_obj=True, x_true=x)

    fig = plt.figure(figsize=(18, 10))
    gs = fig.add_gridspec(3, 4)
    fig.suptitle(f"Analisi: {name}")

    ax0 = fig.add_subplot(gs[0, 0]); ax0.imshow(x, cmap='gray'); ax0.set_title("Originale"); ax0.axis('off')
    ax1 = fig.add_subplot(gs[0, 1]); ax1.imshow(y_delta, cmap='gray'); ax1.set_title(f"Corrotta (Rumore {noise_level})"); ax1.axis('off')
    ax2 = fig.add_subplot(gs[0, 2]); ax2.imshow(np.clip(x_naive, 0, 1), cmap='gray'); ax2.set_title(f"Naive\nER={err_naive[-1]:.3f}"); ax2.axis('off')
    ax3 = fig.add_subplot(gs[0, 3]); ax3.imshow(np.clip(x_tik_gt, 0, 1), cmap='gray'); ax3.set_title(f"Tikhonov (GT)\nER={err_tik_gt[-1]:.3f}"); ax3.axis('off')

    ax4 = fig.add_subplot(gs[1, 0]); ax4.imshow(np.clip(x_tv_gt, 0, 1), cmap='gray'); ax4.set_title(f"Total Variation (GT)\nER={err_tv_gt[-1]:.3f}"); ax4.axis('off')
    
    ax5 = fig.add_subplot(gs[1, 1]); ax5.loglog(lambdas_tik, errs_tik, '-o'); ax5.plot(l_tik_gt, min(errs_tik), 'ro', label='Minimo'); ax5.set_title("Ricerca λ Tikhonov (GT)"); ax5.set_xlabel("λ"); ax5.set_ylabel("Errore Assoluto"); ax5.grid(True)
    ax6 = fig.add_subplot(gs[1, 2]); ax6.loglog(lambdas_tik, res_tik, '-o', color='g'); ax6.axhline(target_res, color='r', linestyle='--', label='Target'); ax6.plot(l_tik_dp, res_tik[idx_dp], 'o', color='orange', label='Scelto'); ax6.set_title("Ricerca λ Tikhonov (DP)"); ax6.set_xlabel("λ"); ax6.set_ylabel("Residuo"); ax6.grid(True); ax6.legend()
    ax7 = fig.add_subplot(gs[1, 3]); ax7.loglog(lambdas_tv, errs_tv, '-o', color='m'); ax7.plot(l_tv_gt, min(errs_tv), 'ro'); ax7.set_title("Ricerca λ TV (GT)"); ax7.set_xlabel("λ"); ax7.set_ylabel("Errore Assoluto"); ax7.grid(True)

    ax8 = fig.add_subplot(gs[2, :])
    ax8.semilogy(err_naive, label="Naive (CGLS)")
    ax8.semilogy(err_tik_gt, label=f"Tikhonov GT (λ={l_tik_gt:.1e})")
    ax8.semilogy(err_tv_gt, label=f"TV GT (λ={l_tv_gt:.1e})", color='g', linewidth=2)
    ax8.set_title("Errore Relativo vs Iterazioni"); ax8.set_xlabel("Iterazione"); ax8.set_ylabel("Errore Relativo"); ax8.legend(); ax8.grid(True)

    plt.tight_layout(); plt.show()
    
    m_naive = compute_metrics(x, np.clip(x_naive, 0, 1))
    m_tik_dp = compute_metrics(x, np.clip(x_tik_dp, 0, 1))
    m_tik_gt = compute_metrics(x, np.clip(x_tik_gt, 0, 1))
    m_tv_gt = compute_metrics(x, np.clip(x_tv_gt, 0, 1))
    
    return [
        {"Scenario": name, "Metodo": "Naive", "ER": m_naive[0], "PSNR": m_naive[1], "SSIM": m_naive[2], "lambda": np.nan},
        {"Scenario": name, "Metodo": "Tikhonov_DP", "ER": m_tik_dp[0], "PSNR": m_tik_dp[1], "SSIM": m_tik_dp[2], "lambda": l_tik_dp},
        {"Scenario": name, "Metodo": "Tikhonov_GT", "ER": m_tik_gt[0], "PSNR": m_tik_gt[1], "SSIM": m_tik_gt[2], "lambda": l_tik_gt},
        {"Scenario": name, "Metodo": "TV_GT", "ER": m_tv_gt[0], "PSNR": m_tv_gt[1], "SSIM": m_tv_gt[2], "lambda": l_tv_gt}
    ]

def run_all_deblurring():
    print("\n" + "="*60 + "\nIMAGE DEBLURRING ANALYSIS\n" + "="*60)
    img_path = os.path.join(BASE_DIR, "deblur/train.jpg")
    x = np.array(Image.open(img_path).convert("L"), dtype=np.float32) / 255.0
    
    scenarios = [
        ("Scenario Base", 15, 3.5, 0.05),
        ("Rumore Basso / PSF Piccola", 11, 1.5, 0.02),
        ("Rumore Alto / PSF Grande", 19, 5.0, 0.1)
    ]
    
    all_results = []
    for name, k, sig, nl in scenarios:
        res = run_deblur_scenario(name, x, k, sig, nl)
        all_results.extend(res)
        
    print("\n" + "="*80 + "\nRIEPILOGO FINALE DEI RISULTATI\n" + "="*80)
    print(f"{'Scenario':>25} | {'Metodo':>12} | {'ER':>8} | {'PSNR':>8} | {'SSIM':>8} | {'lambda':>10}")
    print("-" * 80)
    for r in all_results:
        l_str = f"{r['lambda']:.2e}" if not np.isnan(r['lambda']) else "NaN"
        print(f"{r['Scenario']:>25} | {r['Metodo']:>12} | {r['ER']:8.4f} | {r['PSNR']:8.2f} | {r['SSIM']:8.4f} | {l_str:>10}")
    print("="*80)

if __name__ == "__main__":
    run_compression()
    run_all_deblurring()