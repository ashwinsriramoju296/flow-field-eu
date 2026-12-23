# flow-field-eu

EU rebrand of [su2code/SU2](https://github.com/su2code/SU2), forked 2026-12-23.

## Licence

SU2 is released under the GNU Lesser General Public License v2.1. This fork stays
open and public. The original licence file (`LICENSE.md`) is kept unchanged, and
the copyright of the SU2 authors stays with them. This fork is not sold as a
closed product.

## What this fork adds

`eu/verify.py` holds pre-flight checks a CFD engineer runs before a SU2 case:
speed of sound, Mach from speed and temperature, Reynolds number, dynamic
pressure, flow regime, and a check that a case file's Mach claim matches its
stated speed.

```bash
python3 eu/verify.py
```

Result on 2026-12-23: 5 tests, all pass.

## Upstream

Not a replacement for upstream. All credit for the solver goes to the SU2
project. Fixes belong upstream.
