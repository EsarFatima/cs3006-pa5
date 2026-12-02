# CS3006 Programming Assignment 5 — Writeup

## Collaboration Declaration

**Student:** Esar Fatima — 23L0888 — M2

**Cluster collaborators:**
- Zara Hassan — 23L0716 — M1
- Haleemah Zaheer — 23L0554 — M3
- Haniya Farooq — 23L2650 — M4

**Declaration**

The code in my repository, for both stages, was written by me alone. The collaboration listed above was limited to setting up and using the cluster.

**Student signature:** Esar Fatima

**Date:** 2 December 2026

---

## Machine Declaration (M1–M4)

The cluster consisted of four Ubuntu machines. M1, M3, and M4 were virtual machines hosted on separate laptops; M2 was reported as a native Linux environment. Each machine was allocated four CPUs and configured with GCC 13.3.0 and Open MPI 4.1.6.

| Field | M1 | M2 | M3 | M4 |
|---|---|---|---|---|
| Student | Zara Hassan | Esar Fatima | Haleemah Zaheer | Haniya Farooq |
| Roll number | 23L0716 | 23L0888 | 23L0554 | 23L2650 |
| Host laptop | Dell Precision 5520 | Not recorded | HP Victus 15-fa1xxx | Lenovo 20S1SFJH1N |
| Environment | VMware | VirtualBox | VirtualBox | VirtualBox |
| OS | Ubuntu 24.04.1 | Ubuntu 24.04.4 | Ubuntu 24.04.4 | Ubuntu 24.04.4 |
| CPU | Xeon E3-1505M v6 | Intel i5-10310U | Intel i5-13420H | Intel i5-10210U |
| Allocated CPUs | 4 | 4 | 4 | 4 |
| RAM | 7.7 GiB | 7.8 GiB | 7.8 GiB | 7.9 GiB |
| Network IP | 10.156.166.123 | 10.156.166.161 | 10.156.166.210 | 10.156.166.101 |
| Network | Bridged VM | Reported wired/unknown | Bridged VM | Bridged VM |
| Adapter link speed | 1000 Mb/s | Not reported (−1) | 1000 Mb/s | 1000 Mb/s |
| Open MPI | 4.1.6 | 4.1.6 | 4.1.6 | 4.1.6 |
| OpenMP threads per rank | 4 | 4 | 4 | 4 |

Each machine was assigned one MPI rank. The four OpenMP threads per rank corresponded to the four CPUs allocated to each machine. Reported virtual-adapter link speeds are adapter values, not measured end-to-end network throughput.

## Cluster Setup and Configuration

The experiments used four Ubuntu machines connected through a shared mobile hotspot. M1, M3, and M4 used bridged virtual-machine network adapters, while M2 was reported as a native Linux environment. Each machine had four allocated CPUs.

Open MPI 4.1.6 and GCC 13.3 were installed on the machines. Hostname entries for M1 through M4 were configured on M1, and MPI hostfiles were prepared with one MPI slot per machine. Passwordless SSH access was configured for the shared `pa5` account to allow MPI to launch processes remotely. A four-machine MPI hello test completed successfully and confirmed that all four hosts could participate.

The sorting experiments used one MPI rank per participating machine and four OpenMP threads per rank, with `OMP_NUM_THREADS=4`. This provided a total of four, eight, twelve, or sixteen threads for configurations using one, two, three, or four machines, respectively.

Network testing revealed limited and asymmetric throughput over the shared hotspot. The measured M1-to-M2 throughput was approximately 418 Kbit/s, compared with approximately 13.7 Mbit/s in the reverse direction. UDP testing at 1 Mbit/s also showed approximately 11% packet loss. These network limitations contributed to the high communication overhead observed in distributed experiments and prevented completion of the full-size multi-machine run.

Machine details, hostfiles, cluster connectivity tests, and experiment measurements are included in the repository under `machines/`, `hosts/`, `team_shared_evidence/`, `logs/`, and `results/`.


## Part A: OpenMP Quicksort Experiments

### A4. Cutoff Selection and Thread Scaling

The A4 experiments used an input size of 134,217,728 keys and seed 3006.

**Cutoff sweep (four threads)**

| Cutoff | Median runtime (seconds) |
|---:|---:|
| 4096 | 20.533719 |
| 65536 | 18.058772 |
| 1048576 | 17.949467 |

Of the three tested cutoff values, 1048576 produced the lowest median runtime. Its improvement over cutoff 65536 was relatively small.

**Thread scaling (cutoff 1048576)**

| Threads | Median runtime (seconds) | Speedup |
|---:|---:|---:|
| 1 | 17.354362 | 1.0000 |
| 2 | 19.679727 | 0.8818 |
| 4 | 16.995036 | 1.0211 |

Speedup was calculated relative to the one-thread median:

\[
S(t)=\frac{T(1)}{T(t)}
\]

The four-thread configuration achieved a speedup of approximately 1.0211 over one thread, which is substantially below the ideal speedup of 4. The two-thread configuration was slower than the one-thread configuration. This suggests that parallel overhead and the sequential portions of quicksort limited the benefit of additional threads.

The cutoff sweep indicates that larger cutoffs performed better among the three tested values. A cutoff that is too small can create excessive task-scheduling overhead, while a cutoff that is too large can reduce available parallelism.

## Part D: Performance Evaluation

The prescribed Part D workload was 134,217,728 keys with seed 3006. The full-size sequential baseline and one-machine M1 measurements were completed, but both used cutoff 4096 rather than the best cutoff identified in A4 (1048576). The full-size multi-machine experiment could not be completed because of repeated timeouts.

A reduced workload of 1,000,000 keys was evaluated as an alternative experiment. Three runs were recorded for each configuration from one to four machines. These results are supplementary and do not replace the prescribed full-size multi-machine experiment.

The alternative experiment also used seed 3006 and cutoff 4096, with four OpenMP threads per MPI rank. Therefore, neither the full-size nor reduced-workload Part D measurements used the selected A4 cutoff. These deviations are stated to distinguish the completed measurements from the prescribed configuration.

The raw measurements, median summaries, derived metrics, and plots are included in the project `results/` directory.

### Full-Size Sequential and One-Machine Results

For the prescribed workload of 134,217,728 keys, the sequential baseline had a median runtime of 16.025903 seconds across three runs. The one-machine M1 MPI configuration had a median runtime of 7.146605 seconds across three runs, corresponding to a speedup of approximately 2.2425× over the sequential baseline.

Both measurements used cutoff 4096 rather than the A4-selected cutoff of 1048576. The full-size two-machine attempt timed out, so full-size results for the remaining multi-machine configurations could not be obtained.


### Part D Results: Reduced-Workload Experiment

The sequential baseline for the 1,000,000-key workload was 0.090098 seconds (median of three runs). The hybrid one-machine MPI configuration took 0.032028 seconds.

| Machines | Total cores | T (s) | Tlocal (s) | Tcomm (s) | Tmerge (s) | S(m) | Srel(m) | Enode | Ecore |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 0.032028 | 0.032027 | 0.000000 | 0.000000 | 2.813101 | 1.000000 | 1.000000 | 0.703275 |
| 2 | 8 | 50.816625 | 0.014742 | 49.967034 | 0.002641 | 0.001773 | 0.000630 | 0.000315 | 0.000222 |
| 3 | 12 | 166.205122 | 0.023574 | 166.147534 | 0.005566 | 0.000542 | 0.000193 | 0.000064 | 0.000045 |
| 4 | 16 | 135.950131 | 0.022087 | 133.687672 | 0.013814 | 0.000663 | 0.000236 | 0.000059 | 0.000041 |

The metrics were calculated using:

S(m) = Ts / T(m)
Srel(m) = T(1) / T(m)
Enode(m) = Srel(m) / m
Ecore(m) = S(m) / C(m)

The results show that adding machines did not improve performance for this workload. Communication time dominated the two-, three-, and four-machine configurations. The four-machine median was lower than the three-machine median, but both were substantially slower than the one-machine configuration.

## Part E: Analysis

### E1. OpenMP Quicksort Speedup and Cutoff

The A4 thread-scaling experiment used 134,217,728 keys and cutoff 1048576. The median total runtimes were 17.354362 seconds with one thread, 19.679727 seconds with two threads, and 16.995036 seconds with four threads. The measured four-thread speedup over one thread was:

S4 = 17.354362 / 16.995036 = 1.0211

This is substantially below the ideal speedup of 4. At the beginning of quicksort, the array must be partitioned around a pivot before the two resulting subarrays can be processed independently. This initial partitioning limits the parallelism. Amdahl's law explains why the sequential portion limits the overall speedup.

A cutoff that is too small creates many small tasks and increases scheduling and synchronization overhead. A cutoff that is too large creates fewer tasks and may leave threads underutilized.

The cutoff sweep compared 4096, 65536, and 1048576 using four threads. Their median total runtimes were 20.533719, 18.058772, and 17.949467 seconds, respectively. Therefore, 1048576 was the best of the three tested cutoffs, although its improvement over 65536 was small.

### E2. Scaling, Communication Overhead, and a Fifth Machine

The reduced-workload experiment did not demonstrate positive scaling. The median runtime increased from 0.032028 seconds with one machine to 50.816625 seconds with two machines and 166.205122 seconds with three machines. With four machines, the median decreased to 135.950131 seconds, but it remained substantially higher than the one-machine runtime.

Communication was the dominant component of execution time. It accounted for approximately 98.33% of the two-machine runtime, 99.97% of the three-machine runtime, and 98.34% of the four-machine runtime. The implementation uses MPI_Sendrecv for neighbor exchanges during odd-even transposition phases. These repeated exchanges and synchronization requirements introduce communication overhead that can outweigh the benefit of distributing the sorting work.

Network bandwidth and latency can affect the time required to exchange data. However, the available measurements do not isolate network transfer time from all other communication and waiting costs, so they are insufficient to calculate a reliable network bandwidth value.

Adding a fifth machine would not necessarily improve performance. It would distribute the keys among more ranks, but it would also introduce additional communication and synchronization. Given the poor scaling observed in the reduced-workload experiment, a fifth machine might make performance worse rather than better. A reliable conclusion would require an actual five-machine measurement.

### E3. Identifying the Slowest Machine

The per-rank timings indicate that the communication bottleneck varied with the number of machines. In the two-machine experiment, M1 (rank 0) consistently recorded substantially more communication time than M2 (rank 1).

In the four-machine experiment, M3 (rank 2, `haleemah-vmware`) recorded the highest communication time in all three runs: 266.986 s, 133.688 s, and 129.343 s. Therefore, M3 was the strongest candidate for the communication bottleneck in the four-machine configuration.

These measurements suggest that communication performance, rather than local sorting time, was the main limitation. However, the timings alone do not establish the underlying cause; network conditions, communication contention, and system load may all contribute. The three-machine recovered records contain aggregate timings only, so they cannot identify an individual slowest rank.

### E4. Why Exactly p Odd-Even Phases Are Necessary

Odd-even transposition sorting alternates between even and odd neighbor pairs. During each phase, neighboring processes exchange their sorted local key sequences and retain the appropriate lower or higher portion of the combined keys. This compare-split operation moves keys toward their correct global process ranges.

With p processes arranged in a linear order, a key may need to cross as many as p-1 process boundaries to reach its correct process. Each phase allows movement across a neighboring process boundary, while alternating even and odd phases ensures that all adjacent process pairs get an opportunity to compare and exchange. Therefore, p phases are sufficient to complete the distributed ordering.

Using fewer than p phases does not guarantee that keys have enough opportunities to move across all required process boundaries. The algorithm consequently performs p phases to guarantee global ordering, assuming the local sequences are initially sorted and each compare-split exchange is correct.

## AI Use Disclosure

ChatGPT was used for explaining assignment concepts, troubleshooting the development environment and MPI execution, interpreting test results and performance measurements, providing Git guidance, and assisting with documentation and report drafting. The sorting implementation code was written by the student and was not written or modified by ChatGPT.
