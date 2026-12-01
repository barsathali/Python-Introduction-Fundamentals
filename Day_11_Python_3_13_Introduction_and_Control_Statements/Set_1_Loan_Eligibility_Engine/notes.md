# Loan Eligibility Engine

Sample rules: age 21–60; positive income; EMI/income <= 50%; credit score 300–900 with minimum 600; salaried or self-employed; at most three existing loans. `match/case` maps score bands to sample products/rates. The loop uses `continue` for malformed rows, `break` at three approvals, and `else` if no break occurs. All local variables have annotations and output uses f-strings. Thresholds/rates are illustrative because the assignment does not provide exact values.
