CS3006 PA5 - SHARED TEAM CLUSTER AND EXPERIMENT EVIDENCE

PART C - SHARED CLUSTER MATERIAL
machines/
    M1.txt, M2.txt, M3.txt, M4.txt
    cluster_setup.txt

hosts/
    hosts1, hosts2, hosts3, hosts4

logs/
    cluster_hello.txt

PART D - EXPERIMENTAL EVIDENCE
results/
    raw.csv
    part_d_summary_1m.csv
    part_d_metrics_1m.csv
    part_d_speedup_1m.png
    part_d_relative_speedup_1m.png
    part_d_efficiency_1m.png
    measurement_notes.txt

logs/
    part_d_m1_1m.txt
    part_d_m2_1m.txt
    part_d_m3_1m.txt
    part_d_m3_1m_recovered_from_raw.txt
    part_d_m4_1m.txt
    part_d_sequential_1m.txt

FULL-SIZE ATTEMPT EVIDENCE
    part_d_sequential.txt
    part_d_m1.txt
    part_d_m2_fullsize_attempt1.txt

EXPERIMENT CONFIGURATION
    The 1M-key distributed experiment used seed 3006 and cutoff 4096.
    Three runs were recorded for each process count, m=1,2,3,4.
    Machines were added in label order:
    m=1: M1
    m=2: M1 + M2
    m=3: M1 + M2 + M3
    m=4: M1 + M2 + M3 + M4

IMPORTANT
    The 1M-key experiment is an alternative workload, not the
    specified 134217728-key Part D workload.
    The full-size M2 attempt timed out.
    The 1M Part D measurements were generated using Zara's
    oddeven executable. M3's recovered log was reconstructed
    from raw.csv, not captured as original terminal output.

    This package shares the team's cluster evidence and the
    recorded experiment for reference. It does not contain
    teammates' individual source code or individual reports.
