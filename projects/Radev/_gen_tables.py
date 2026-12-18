#!/usr/bin/env python3
"""Generate complete HTML tables from LaTeX data."""

# IID Noul table data from LaTeX
iid_noul_data = [
    ("LLaVA-Med-7B", 39.94, 50.61, 61.31, 0.35, 0.71),
    ("RadFM", 58.88, 50.03, 51.72, 0.11, 0.47),
    ("CT-Chat", 41.92, 50.09, 52.07, 0.34, 0.71),
    ("M3D-Phi3-4B", 47.48, 54.55, 57.85, 0.50, 1.01),
    ("M3D-Llama2-7B", 52.31, 50.45, 52.27, 0.18, 0.61),
    ("Merlin", 66.56, 56.06, 79.70, 0.16, 0.43),
    ("HealthGPT-M3", 43.14, 49.79, 55.40, 0.32, 0.71),
    ("Med3DVLM", 63.13, 50.44, 54.94, 0.28, 0.65),
    ("Lingshu-7B", 47.08, 53.12, 63.56, 0.19, 0.57),
    ("InternVL3.5-8B", 43.94, 53.67, 72.44, 0.24, 0.57),
    ("Hulu-med-4B", 50.71, 57.72, 74.71, 0.13, 0.47),
    ("Hulu-med-7B", 64.67, 61.73, 78.71, 0.07, 0.41),
    ("MedGemma-1.5-4B", 40.26, 50.00, 67.52, 0.57, 1.12),
    ("MedGemma-2-E4B", 54.60, 51.90, 64.24, 0.21, 0.58),
    ("Qwen3.5-4B", 53.16, 58.44, 75.02, 0.15, 0.51),
    ("Qwen3.5-9B", 57.90, 63.08, 76.58, 0.09, 0.44),
    ("OmniCT-3B", 44.79, 52.28, 56.73, 0.16, 0.54),
    ("OmniCT-7B", 44.86, 51.86, 53.20, 0.18, 0.56),
    ("HealthGPT-Pro-4B", 70.96, 65.90, 76.68, 0.10, 0.41),
    ("HealthGPT-Pro-8B", 62.03, 68.04, 77.31, 0.02, 0.45),
    ("ClinFusion-8B", 65.66, 56.58, 64.68, 0.08, 0.44),
    ("GPT-5.4", 70.23, 69.24, None, None, None),
    ("Sage-Med-Preview", 64.14, 57.57, 74.91, 0.16, 0.48),
    ("OmniMed-Jev", 59.68, 50.55, 50.66, 0.39, 0.78),
    ("Intern-Decision-2B", 56.81, 60.04, 70.13, 0.02, 0.49),
    ("Intern-Decision-4B", 64.57, 60.42, 72.04, 0.03, 0.43),
    ("Jev-1.14", 71.39, 65.14, 79.31, 0.04, 0.37),
    ("GPT-6 Luna Decisions", 74.62, 67.53, 78.45, 0.21, 0.45),
    ("Radev-0.8B (ours)", 90.17, 72.01, 87.28, 0.01, 0.14),
    ("Radev-2B (ours)", 90.35, 73.51, 88.33, 0.01, 0.14),
    ("Radev-4B (ours)", 90.62, 75.39, 88.06, 0.01, 0.14),
]

# IID Choice table data from LaTeX
iid_choice_data = [
    ("LLaVA-Med-7B", 19.69, 49.82, 50.15, 0.42, 1.05),
    ("RadFM", 39.36, 49.92, 50.42, 0.25, 0.89),
    ("CT-Chat", 22.30, 50.21, 52.22, 0.41, 1.11),
    ("M3D-Phi3-4B", 9.71, 50.01, 50.95, 0.85, 1.72),
    ("M3D-Llama2-7B", 8.72, 50.01, 50.39, 0.81, 1.67),
    ("Merlin", 38.22, 50.56, 61.49, 0.14, 0.77),
    ("HealthGPT-M3", 23.12, 50.19, 52.93, 0.25, 0.89),
    ("Med3DVLM", 28.74, 50.89, 52.75, 0.52, 1.21),
    ("Lingshu-7B", 20.79, 52.34, 58.33, 0.27, 0.93),
    ("InternVL3.5-8B", 20.23, 49.34, 49.62, 0.48, 1.16),
    ("Hulu-med-4B", 30.31, 52.86, 64.08, 0.27, 0.94),
    ("Hulu-med-7B", 29.00, 56.00, 67.44, 0.17, 0.83),
    ("MedGemma-1.5-4B", 38.70, 50.51, 55.07, 0.35, 0.93),
    ("MedGemma-2-E4B", 24.46, 50.42, 53.70, 0.46, 1.08),
    ("Qwen3.5-4B", 29.69, 52.54, 64.87, 0.29, 0.92),
    ("Qwen3.5-9B", 36.64, 54.52, 67.60, 0.24, 0.79),
    ("OmniCT-3B", 23.79, 50.25, 55.46, 0.37, 1.00),
    ("OmniCT-7B", 19.44, 50.57, 54.89, 0.33, 0.97),
    ("HealthGPT-Pro-4B", 37.50, 55.73, 69.57, 0.07, 0.74),
    ("HealthGPT-Pro-8B", 35.93, 55.89, 67.80, 0.08, 0.76),
    ("ClinFusion-8B", 37.65, 51.26, 56.51, 0.11, 0.72),
    ("GPT-5.4", 45.92, 64.31, None, None, None),
    ("Sage-Med-Preview", 38.35, 57.93, 70.40, 0.18, 0.78),
    ("OmniMed-Jev", 36.06, 51.39, 57.91, 0.37, 0.93),
    ("Intern-Decision-2B", 38.05, 58.92, 68.82, 0.03, 0.72),
    ("Intern-Decision-4B", 45.49, 57.37, 65.17, 0.02, 0.68),
    ("Jev-1.14", 50.99, 58.52, 71.78, 0.02, 0.63),
    ("GPT-6 Luna Decisions", 53.36, 67.08, 78.95, 0.20, 0.68),
    ("Radev-0.8B (ours)", 71.63, 62.80, 82.14, 0.02, 0.40),
    ("Radev-2B (ours)", 72.13, 63.63, 83.61, 0.02, 0.40),
    ("Radev-4B (ours)", 72.24, 65.04, 83.77, 0.01, 0.39),
]

# IID Score table data from LaTeX
iid_score_data = [
    ("LLaVA-Med-7B", 0.75, 0.14, 0.15, 0.19, 0.93),
    ("RadFM", 0.93, 0.21, 0.07, 0.54, 1.19),
    ("CT-Chat", 0.96, 0.18, -0.08, 0.46, 1.03),
    ("M3D-Phi3-4B", 0.99, 0.21, 0.11, 0.51, 1.13),
    ("M3D-Llama2-7B", 1.00, 0.22, -0.01, 0.60, 1.32),
    ("Merlin", 0.70, 0.14, 0.13, 0.24, 0.89),
    ("HealthGPT-M3", 1.04, 0.18, 0.06, 0.12, 0.83),
    ("Med3DVLM", 0.80, 0.17, 0.29, 0.44, 1.04),
    ("Lingshu-7B", 1.33, 0.22, 0.19, 0.19, 0.89),
    ("InternVL3.5-8B", 1.05, 0.17, -0.02, 0.09, 0.78),
    ("Hulu-med-4B", 1.06, 0.17, 0.24, 0.11, 0.80),
    ("Hulu-med-7B", 1.39, 0.24, 0.22, 0.25, 0.95),
    ("MedGemma-1.5-4B", 1.07, 0.19, 0.19, 0.27, 0.94),
    ("MedGemma-2-E4B", 0.60, 0.12, 0.02, 0.28, 0.84),
    ("Qwen3.5-4B", 1.12, 0.19, 0.23, 0.14, 0.85),
    ("Qwen3.5-9B", 1.27, 0.22, 0.19, 0.16, 0.88),
    ("OmniCT-3B", 1.17, 0.21, 0.07, 0.30, 0.93),
    ("OmniCT-7B", 0.88, 0.15, 0.02, 0.19, 0.81),
    ("HealthGPT-Pro-4B", 1.05, 0.17, 0.30, 0.13, 0.80),
    ("HealthGPT-Pro-8B", 0.93, 0.15, 0.34, 0.09, 0.77),
    ("ClinFusion-8B", 1.02, 0.17, 0.22, 0.09, 0.81),
    ("GPT-5.4", 0.75, None, 0.46, None, None),
    ("Sage-Med-Preview", 0.77, 0.14, 0.39, 0.14, 0.77),
    ("OmniMed-Jev", 0.79, 0.17, 0.11, 0.31, 0.93),
    ("Intern-Decision-2B", 0.57, 0.10, 0.40, 0.07, 0.68),
    ("Intern-Decision-4B", 0.52, 0.10, 0.35, 0.13, 0.73),
    ("Jev-1.14", 0.60, 0.12, 0.36, 0.21, 0.79),
    ("GPT-6 Luna Decisions", 0.68, 0.14, 0.46, 0.41, 0.96),
    ("Radev-0.8B (ours)", 0.40, 0.06, 0.60, 0.01, 0.41),
    ("Radev-2B (ours)", 0.38, 0.06, 0.57, 0.03, 0.40),
    ("Radev-4B (ours)", 0.39, 0.06, 0.60, 0.03, 0.40),
]

# OOD table data from LaTeX
ood_data = [
    ("LLaVA-Med-7B", 35.80, 55.80, 17.60, 58.50, 0.65, 0.15),
    ("RadFM", 55.70, 43.50, 55.40, 46.00, 0.58, 0.13),
    ("CT-Chat", 40.00, 39.70, 8.90, 51.30, 1.44, 0.23),
    ("M3D-Llama2-7B", 41.80, 53.10, 15.70, 51.40, 0.99, 0.22),
    ("Merlin", 61.30, 69.90, 11.20, 62.70, 0.50, 0.14),
    ("HealthGPT-M3", 42.30, 47.90, 22.60, 50.60, 1.13, 0.19),
    ("Med3DVLM", 56.40, 60.30, 9.10, 53.90, 0.91, 0.20),
    ("Lingshu-7B", 41.54, 62.30, 15.86, 58.22, 1.61, 0.27),
    ("InternVL3.5-8B", 42.00, 64.70, 18.10, 56.70, 0.95, 0.16),
    ("Hulu-med-7B", 64.90, 66.20, 19.60, 71.40, 1.42, 0.24),
    ("Qwen3.5-9B", 54.31, 65.60, 25.34, 61.76, 1.19, 0.19),
    ("OmniCT-7B", 41.80, 45.40, 14.00, 57.00, 0.94, 0.15),
    ("HealthGPT-Pro-8B", 56.70, 71.60, 35.00, 70.20, 0.99, 0.16),
    ("ClinFusion-8B", 55.73, 47.40, 58.18, 57.17, 1.14, 0.18),
    ("MedGemma-1.5-4B", 39.95, 56.73, 44.94, 56.99, 0.84, 0.15),
    ("MedGemma-2-E4B", 58.24, 56.20, 26.34, 51.21, 0.37, 0.11),
    ("Sage-Med-Preview", 63.40, 70.11, 27.59, 63.95, 0.62, 0.12),
    ("GPT-5.4", 63.93, None, 36.70, None, 0.76, None),
    ("OmniMed-Jev", 59.90, 43.80, 54.20, 61.80, 0.56, 0.12),
    ("Intern-Decision-4B", 63.30, 64.60, 53.70, 58.60, 0.32, 0.11),
    ("Jev-1.14", 62.90, 71.70, 53.30, 67.90, 0.50, 0.12),
    ("GPT-6 Luna Decisions", 67.30, 74.60, 53.60, 79.00, 0.75, 0.17),
    ("Radev-0.8B (ours)", 70.60, 76.70, 69.16, 76.03, 0.30, 0.03),
    ("Radev-2B (ours)", 73.37, 78.64, 70.16, 77.15, 0.31, 0.04),
    ("Radev-4B (ours)", 72.61, 79.81, 70.29, 82.40, 0.32, 0.04),
]

def fmt(v):
    """Format value, return '-' for None."""
    return f"{v:.2f}" if v is not None else "-"

def fmt_int(v):
    """Format value, return '-' for None."""
    return f"{v}" if v is not None else "-"

# Generate IID Noul table
print("=== IID Noul Table ===")
for i, (model, acc, mbacc, mauc, ece, brier) in enumerate(iid_noul_data, 1):
    is_ours = "(ours)" in model
    model_html = f"<b>{model}</b>" if is_ours else model
    print(f'<tr><td>{i}</td><td style="text-align: left;">{model_html}</td><td>{fmt_int(acc)}</td><td>{fmt_int(mbacc)}</td><td>{fmt_int(mauc)}</td><td>{fmt(ece)}</td><td>{fmt(brier)}</td></tr>')

print("\n=== IID Choice Table ===")
for model, acc, mbacc, mauc, ece, brier in iid_choice_data:
    is_ours = "(ours)" in model
    model_html = f"<b>{model}</b>" if is_ours else model
    print(f'<tr><td style="text-align: left;">{model_html}</td><td>{fmt_int(acc)}</td><td>{fmt_int(mbacc)}</td><td>{fmt_int(mauc)}</td><td>{fmt(ece)}</td><td>{fmt(brier)}</td></tr>')

print("\n=== IID Score Table ===")
for model, mae, krps, qwk, ece, brier in iid_score_data:
    is_ours = "(ours)" in model
    model_html = f"<b>{model}</b>" if is_ours else model
    print(f'<tr><td style="text-align: left;">{model_html}</td><td>{fmt(mae)}</td><td>{fmt(krps)}</td><td>{fmt(qwk)}</td><td>{fmt(ece)}</td><td>{fmt(brier)}</td></tr>')

print("\n=== OOD Table ===")
for model, noul_acc, noul_mauc, choice_acc, choice_mauc, score_mae, score_krps in ood_data:
    is_ours = "(ours)" in model
    model_html = f"<b>{model}</b>" if is_ours else model
    print(f'<tr><td style="text-align: left;">{model_html}</td><td>{fmt_int(noul_acc)}</td><td>{fmt_int(noul_mauc)}</td><td>{fmt_int(choice_acc)}</td><td>{fmt_int(choice_mauc)}</td><td>{fmt(score_mae)}</td><td>{fmt(score_krps)}</td></tr>')
