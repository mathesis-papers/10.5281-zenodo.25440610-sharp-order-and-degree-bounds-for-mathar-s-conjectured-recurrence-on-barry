Sharp order and degree bounds for Mathar's conjectured recurrence on Barry's Catalan diagonals
Haobo Ma and Wenlin Zhang, CC BY 4.0

Build with Tectonic 0.17.0 by running "tectonic note.tex". Alternatively run
"pdflatex note.tex" twice. The bibliography is included.

Run "python3 verify.py" with Python 3.8 or later and compare the output with
verification.txt. The checker divides both series exactly through degree 257,
tests the 31 printed coefficients, the paired and row formulas, and the
diagonal and row recurrences. For Theorem 2 it computes the rank modulo
1000003 of matrices with entries n^i v_(n-j), for 0 <= i <= h, 0 <= j <= r
and r <= n <= r+119. The nullities are finite comparisons with the rational
dimensions proved in the paper.

The pinned Lean declaration A117187MatharRecurrence.result covers the
normalized root, denominator inverse, series bridge and diagonal recurrence.
Theorem 2 and the companion results have written proofs.
