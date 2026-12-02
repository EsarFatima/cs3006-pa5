# CS3006 Programming Assignment 5

## Overview

This project implements and evaluates three sorting approaches:
- Sequential quicksort
- Shared-memory parallel quicksort using OpenMP
- Distributed-memory odd-even transposition sorting using MPI

It compares correctness and performance across sequential, shared-memory, and distributed-memory configurations.

## Project Structure

- `src/` - Sequential quicksort, OpenMP quicksort, local sorting driver, and MPI sorting driver.
- `hosts/` - Hostfiles for one to four cluster machines.
- `machines/` - Machine and environment information.
- `logs/` - Correctness tests and experiment execution logs.
- `results/` - CSV measurements, summaries, metrics, and plots.
- `team_shared_evidence/` - Preserved shared team evidence.
- `Makefile` - Build and cleanup targets.
- `pa5_common.h` - Shared assignment support definitions.

## Requirements

- GCC
- GNU Make
- OpenMP support
- MPI implementation (such as Open MPI)

## Build

Build both executables:

    make

Remove generated executables:

    make clean

The build produces:
- `localsort` - Sequential/OpenMP sorting driver.
- `oddeven` - MPI sorting driver.

## Running the Programs

Both programs accept the number of keys, random seed, and quicksort cutoff.

Sequential/OpenMP driver:

    ./localsort <n> <seed> <cutoff>

Example:

    OMP_NUM_THREADS=4 ./localsort 1000000 3006 4096

MPI driver on one machine:

    OMP_NUM_THREADS=4 mpirun --oversubscribe -np 4 ./oddeven 1000000 3006 4096

MPI driver across the four configured machines:

    OMP_NUM_THREADS=4 mpirun --hostfile hosts/hosts4 -np 4 ./oddeven 1000000 3006 4096

The multi-machine command requires the cluster machines to be reachable and configured for passwordless SSH and hostname resolution. The local MPI tests documented below do not, by themselves, establish a successful multi-machine Part D run.

## Correctness Testing

The following test outputs are preserved in `logs/`:

- `sequential_correctness.txt` - Sequential sorting smoke test.
- `openmp_correctness.txt` - OpenMP tests covering random/duplicate, sorted, reverse-sorted, all-equal, single-element, and empty inputs.
- `mpi_correctness.txt` - Four-process MPI test.
- `mpi_uneven_correctness.txt` - Four-process MPI test with uneven data distribution.
- `mpi_two_process_correctness.txt` - Two-process MPI test.

These local MPI tests check the executable on a single machine; they are separate from the multi-machine performance experiment.

## Part A4: Cutoff Selection

The cutoff sweep was performed with four OpenMP threads, 134,217,728 keys, and seed 3006.

Three cutoffs were tested: 4096, 65536, and 1048576. Based on the median recorded total runtime, 1048576 was the best of the three tested values.

The thread-scaling experiment was also recorded with cutoff 1048576. Its results are preserved in `logs/partA_experiments.txt`.

## Machine Configuration

The machine reports in `machines/` record four physical cores for each of M1, M2, M3, and M4. The recorded distributed experiments therefore used four OpenMP threads per MPI process.

## Part D: Performance Experiments

### Reduced-size distributed experiment

The preserved distributed experiment evidence includes a 1,000,000-key workload using seed 3006 and cutoff 4096. Three runs were recorded for each process count:

- 1 process: M1
- 2 processes: M1 and M2
- 3 processes: M1, M2, and M3
- 4 processes: M1, M2, M3, and M4

The corresponding raw measurements, summaries, metrics, plots, and execution logs are preserved in `results/` and `logs/`.

This 1,000,000-key workload was used as an alternative experiment after repeated timeouts with the prescribed full-size workload. It is supplementary evidence and does not replace the specified 134,217,728-key experiment.

### Full-size experiment and limitations

The prescribed workload was 134,217,728 keys. Three successful sequential baseline runs and three successful M1 runs are preserved.

The recorded M2 full-size attempt timed out. Full-size M3 and M4 results are not available in this evidence set. Consequently, a complete full-size multi-machine comparison could not be obtained.

There is also a configuration difference: the recorded Part D runs used cutoff 4096, whereas the A4 cutoff sweep identified 1048576 as the best of the three tested cutoffs. The Part D measurements should therefore be interpreted as measurements of the recorded configuration, not as a complete evaluation using the selected A4 cutoff.

### Evidence notes

The original M3 1,000,000-key terminal log was truncated. A recovered log is included and was reconstructed from the recorded raw CSV data; it is not an original terminal capture.

The original shared-evidence README incorrectly attributed the 1,000,000-key measurements to Zara's executable. The measurements were generated using Esaar's `oddeven` executable; that attribution was a documentation error.

## Results Files

The `results/` directory contains:
- `raw.csv` - Recorded raw measurements.
- `part_d_summary_1m.csv` - Summary of the 1,000,000-key experiment.
- `part_d_metrics_1m.csv` - Derived performance metrics.
- `measurement_notes.txt` - Experiment notes.
- PNG files - Performance and efficiency plots.

## Evidence and Attribution

Shared cluster configuration and team evidence are preserved under `team_shared_evidence/`. The hostfiles are also available under `hosts/`.

The experiment limitations and recovered-log status are stated above so that the available evidence is not mistaken for a complete full-size multi-machine evaluation.
