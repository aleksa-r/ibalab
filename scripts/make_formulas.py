"""Render the README's display formulas as images, so that they read the same on GitHub, in its mobile app and in
the Streamlit app (none of which agree on LaTeX). Matplotlib's mathtext, no TeX installation needed.

    python scripts/make_formulas.py      # -> docs/figures/eq/*.png
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "docs" / "figures" / "eq"

EQUATIONS = {  # one image per formula; a list stacks its lines, so that an image stays narrow enough for a phone
    # value of a logical function: its generalized Boolean polynomial (Radojević)
    "gbp": [
        r"$\varphi^{\otimes}(x)=\sum_{S\subseteq\Omega}\sigma_{\varphi}(S)\,\alpha^{\otimes}(S)(x),$",
        r"$\alpha^{\otimes}(S)(x)=\sum_{K\subseteq\Omega\setminus S}(-1)^{|K|}\bigotimes_{a_i\in S\cup K}a_i(x)$",
    ],
    "rules": [
        r"$(\varphi\wedge\psi)^{\otimes}=\varphi^{\otimes}\otimes\psi^{\otimes},\qquad(\neg\varphi)^{\otimes}=1-\varphi^{\otimes},$",
        r"$(\varphi\vee\psi)^{\otimes}=\varphi^{\otimes}+\psi^{\otimes}-(\varphi\wedge\psi)^{\otimes}$",
    ],
    "la": [r"$\mathrm{LA}(x)=\sum_{i}w_i\,\varphi_i^{\otimes}(x),\qquad w_i\geq 0,\quad\sum_{i}w_i=1$"],
    "scaling": [
        r"$\mathrm{min\text{-}max}:\quad a(x)=0.01+0.98\,\frac{x-x_{\min}}{x_{\max}-x_{\min}}$",
        r"$\mathrm{rank}:\quad a(x)=0.01+0.98\,\frac{\#\{x_j<x\}+\frac{1}{2}\#\{x_j=x\}}{n}$",
    ],
    "about": [
        r"$a_{\mathrm{about}}(x)=\exp\left(-\frac{1}{2}\left(\frac{x-v}{s}\right)^{2}\right),"
        r"\qquad v=\mathrm{median}(x\mid c),$",
        r"$s=\max\left(\frac{\mathrm{IQR}(x\mid c)}{1.349},\ \frac{\mathrm{sd}(x\mid c)}{2}\right)$",
    ],
    "conj": [
        r"$\varphi_k^{\otimes}=\sum_{K\subseteq N_k}(-1)^{|K|}\bigotimes_{a\in A_k\cup K}a,$",
        r"$\mathrm{under\ the\ product:}\quad\varphi_k^{\otimes}=\prod_{a\in A_k}a\ \prod_{b\in N_k}(1-b)$",
    ],
    "model": [r"$\hat{y}=w_0+\sum_{k=1}^{m}w_k\,\varphi_k^{\otimes}(x)$"],
}
# the same formulas with Serbian words in them
EQUATIONS_SR = {
    "conj": [
        EQUATIONS["conj"][0],
        r"$\mathrm{pod\ proizvodom:}\quad\varphi_k^{\otimes}=\prod_{a\in A_k}a\ \prod_{b\in N_k}(1-b)$",
    ],
    "scaling": [
        r"$\mathrm{min\text{-}max}:\quad a(x)=0{,}01+0{,}98\,\frac{x-x_{\min}}{x_{\max}-x_{\min}}$",
        r"$\mathrm{rang}:\quad a(x)=0{,}01+0{,}98\,\frac{\#\{x_j<x\}+\frac{1}{2}\#\{x_j=x\}}{n}$",
    ],
    "about": [
        r"$a_{\mathrm{oko}}(x)=\exp\left(-\frac{1}{2}\left(\frac{x-v}{s}\right)^{2}\right),"
        r"\qquad v=\mathrm{medijana}(x\mid c),$",
        r"$s=\max\left(\frac{\mathrm{IQR}(x\mid c)}{1{,}349},\ \frac{\mathrm{sd}(x\mid c)}{2}\right)$",
    ],
}


def render(name: str, lines: list[str], suffix: str = "") -> Path:
    plt.rcParams["mathtext.fontset"] = "cm"
    fig = plt.figure(figsize=(0.1, 0.1))
    for i, tex in enumerate(lines):
        fig.text(0, -6.6 * i, tex, fontsize=17, color="#1f2328")  # 0.66 inch between lines
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{name}{suffix}.png"
    fig.savefig(path, dpi=150, bbox_inches="tight", pad_inches=0.15, facecolor="white")
    plt.close(fig)
    return path


def main() -> None:
    for name, lines in EQUATIONS.items():
        print(render(name, lines))
    for name, lines in EQUATIONS_SR.items():
        print(render(name, lines, "_sr"))


if __name__ == "__main__":
    main()
