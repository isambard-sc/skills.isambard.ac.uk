# Storage on BlueCrystal 5 (BC5)

Sources: https://docs.isambard.ac.uk/user-documentation/faqs/bc5-launch/ and
https://docs.isambard.ac.uk/user-documentation/information/system-storage/

BC5 has the same shared storage spaces as the Isambard systems (`$HOME`,
scratch, project and public project directories), with the paths given in
`SKILL.md`. It has no node-local storage. BC5 is in early access and its storage
policies are still being tuned, so check the BC5 FAQ for current known issues
before relying on anything below.

## Critical Rules

1. **Storage environment variables are not set on BC5.** Only `$HOME` is set.
   `$SCRATCHDIR`, `$SCRATCH`, `$PROJECTDIR` and the other storage variables from
   `SKILL.md` are empty, so a job script that uses them will run in the wrong
   directory or fail. Use the paths directly, or set the variables yourself
   first (below).
2. **There is no node-local scratch (`$LOCALDIR`, `/local/user/<UID>`).** Store
   temporary job data in another user storage space, such as `$HOME`.
3. **Nothing is backed up and data is deleted at project end**, as on the other
   systems (see `SKILL.md`). The docs' data retention table does not yet cover
   BC5, so don't quote BC5-specific retention periods.

## Setting the storage variables yourself

The paths follow the pattern in `SKILL.md`. `$HOME` is
`/home/<PROJECT>/<USER>.<PROJECT>`, so read `<PROJECT>` and `<USER>` from it.
Confirm each directory exists before using it:

```bash
echo $HOME
ls -d /scratch/<PROJECT>/<USER>.<PROJECT> /projects/<PROJECT>
```

Then set them, for example in a job script or `~/.bashrc`:

```bash
export SCRATCHDIR=/scratch/<PROJECT>/<USER>.<PROJECT>
export SCRATCH=$SCRATCHDIR
export PROJECTDIR=/projects/<PROJECT>
```

When writing a script that should work on both BC5 and Isambard, fail early if
a variable is empty rather than writing to the wrong place:

```bash
: "${SCRATCHDIR:?SCRATCHDIR is not set - on BC5, set it to your scratch path}"
```

## Quotas

| Area | BC5 |
|---|---|
| `$HOME` | 100 GiB |
| `$PROJECTDIR` | 20 TiB |
| `$SCRATCHDIR` | 5 TiB |
| `$LOCALDIR` | Not available |

The docs give no BC5 file-count (inode) limits.

## SquashFS on BC5

The SquashFS examples in `SKILL.md` mount images under `$SCRATCH`. On BC5,
replace `$SCRATCH` and `$PROJECTDIR` with the full paths, or set the variables
first as above.
