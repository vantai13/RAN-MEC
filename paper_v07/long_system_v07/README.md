# Deadline Protection During RAN–MEC Cutovers
Paper 3, IEEEtran long system draft v07. Authors Tai Van Doan and Dang Van Huynh.

Upload the ZIP to Overleaf and use main.tex with pdfLaTeX/BibTeX. Local command: latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex.

The table and timing figure are already generated and included. Their source is the paired episode data from /home/vantai/brainstorm_idea/r2/reports/2026-12-08_huong3_ack_cutover. To regenerate run python3 tools/receiver_ledger.py on the experiment folder. It records the SHA-256 of each truth summary used. The inherited experiment checks use python3 tools/check_legacy.py /home/vantai/brainstorm_idea/r2/reports. The experiment README identifies simulator builds, raw traces, split manifests and independent audit commands. The receiver control transport remains modeled, distinct from the native LTE data path.

The paper is a complete review draft. Submission, disclosure wording and author review remain separate steps.
