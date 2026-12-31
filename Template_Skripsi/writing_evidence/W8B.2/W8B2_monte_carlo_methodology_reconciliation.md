# Monte Carlo Methodology Reconciliation

The final methodology contains two initial sides and six nominal orientation offsets: `0, 10, 15, 30, 45, 60 degrees`. There are twelve scenario groups, ten paired trials per group, 120 paired initial conditions, and 240 valid controller executions.

The accepted initial-condition dataset is generated from the documented proposal distribution and filtered by geometric feasibility using rejection sampling. The accepted set is therefore conditioned by the feasibility rule and is not described as unrestricted independent uniform sampling. DLM and BSC receive the same initial condition within each pair, which controls the comparison of controller responses.

Infrastructure failures and invalid attempts are accounted for separately from the 240 valid observations. No new execution was launched for W8B.2.
