# MPI on BlueCrystal 5 (BC5)

Source: https://docs.isambard.ac.uk/user-documentation/guides/mpi/mpi-bc5/

BC5 is **not** a Cray system, so none of the Cray MPICH, `PrgEnv-*`, Slingshot 11 or
`cray_shasta` advice in `SKILL.md` applies. BC5 is an `x86_64` cluster (371 standard
nodes, 4 large-memory nodes, 4 GPU nodes) whose compute nodes are linked by RDMA over
Converged Ethernet (RoCE) through Mellanox ConnectX adapters. OpenMPI talks to that
network through UCX (and libfabric).

## Critical Rules

1. **Launch with `srun`, never `mpirun` or `mpiexec`**, so Slurm starts the processes and
   sets the PMI type.
2. **Load the compiler module before OpenMPI.** No modules are loaded at login, and the
   module hierarchy only shows `openmpi4` once `gnu12` is loaded.
3. **Don't set `UCX_NET_DEVICES`.** When you launch with `srun`, Slurm picks the network
   device for UCX.
4. **The default PMI type is `pmix`**, so `--mpi` is optional with `openmpi4`.

## MPI library: OpenMPI 4.1.5

```bash
module load gnu12/12.2.0
module load openmpi4/4.1.5
```

Loading `openmpi4` also loads `hwloc`, `ucx` and `libfabric`:

```console
$ module list
Currently Loaded Modules:
  1) gnu12/12.2.0   2) hwloc/2.13.0   3) ucx/1.20.1   4) libfabric/1.18.0   5) openmpi4/4.1.5
```

`mpicc -show` confirms `gcc` and `-lmpi` from `/opt/ohpc/pub/mpi/openmpi4-gnu12/4.1.5`.

**Mixed node generations:** the `general` partition has two generations of compute node
with different CPU models, and a multi-node job can get a mix. For consistent
performance, or code compiled for one CPU, request a single generation with
`--constraint` (features listed in the BC5 FAQ:
https://docs.isambard.ac.uk/user-documentation/faqs/bc5-launch/).

## PMI

```console
$ srun --mpi=list
MPI plugin types are...
        none
        cray_shasta
        pmi2
        pmix
specific pmix plugin versions available: pmix_v4
```

`cray_shasta` is listed but is for Cray MPICH, which BC5 doesn't have. To be explicit:

```bash
srun --mpi=pmix ./mpi_app
```

## mpi4py

PyPI's `mpi4py` has no MPI library of its own: it uses the `openmpi4` module, so load
the modules before installing and again in every job.

```bash
module load gnu12/12.2.0
module load openmpi4/4.1.5
uv venv mpi4py-env            # or: python3 -m venv mpi4py-env
source mpi4py-env/bin/activate
uv pip install mpi4py         # or: python3 -m pip install mpi4py
```

Job script (2 nodes × 4 ranks):

```bash
#!/usr/bin/env bash
#SBATCH --job-name=mpi4py-test
#SBATCH --nodes=2
#SBATCH --ntasks-per-node=4
#SBATCH --time=00:05:00
#SBATCH --output=mpi4py-test-%j.out

module load gnu12/12.2.0
module load openmpi4/4.1.5
source mpi4py-env/bin/activate

srun python3 mpi_hello.py
```

Use the same `mpi_hello.py` test program as in `SKILL.md` (it compares MPI's world size
and node count with `SLURM_NTASKS` and `SLURM_JOB_NUM_NODES`). A working launch prints
`RESULT: PASS` with the rank-to-node mapping. A broken one reports `world size: 1` on
every rank, because the processes never formed a shared world.
