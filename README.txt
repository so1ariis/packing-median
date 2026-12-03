Exact finite first-moment packing results, December 3, 2026
Author: Jingdian Liu, City University of Hong Kong (Dongguan)

This directory adds the exact five-point result, f(7)=6, and the sharp
cone-potential formula for 0 <= R <= sqrt(5)/2 to the earlier public note.
Only 4.92 < f(6) <= 5 is proved for six points.
This version does not backdate these results to the earlier note.
No claim of globally established first-discovery priority is made.

The manuscript includes the analytic proof and an AI assistance disclosure.
The supplement ZIP contains the exact finite certificate, two arithmetic
replayers, the constant checks, source files, vector figures and a manifest.
Extract the supplement ZIP into an empty folder, then run Python 3.10+:
  python -S verify.py
  python -S verify_fraction.py
  python -S derived_checks.py
Do not use -O or PYTHONOPTIMIZE. All three commands need only the standard
library. Both replayers use the same certificate and analytic reduction;
they are not independent human mathematical reviews.

The certificate has 8,148 nodes and its compressed SHA256 is:
90b74d2b1705ecb0e87292e1d631f1b1e9985c17e1f6ea10a17b954cb4e69201

All three checks passed locally, including after extracting this exact ZIP.
Publication in this repository does not imply acceptance by a journal.
