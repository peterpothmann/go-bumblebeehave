<div align="center">

<img alt="go-Bumble-BEEHAVE" src="docs/logo/go-bumblebeehave-logo-dark.svg" width="560">

[![Tests](https://github.com/peterpothmann/go-bumblebeehave/actions/workflows/tests.yml/badge.svg)](https://github.com/peterpothmann/go-bumblebeehave/actions/workflows/tests.yml)

</div>

go-Bumble-BEEHAVE is the bumblebee model [Bumble-BEEHAVE](https://beehave-model.net/category/bumblebeehave/) ([Becher et al. 2018](#ref-becher2018)) translated from NetLogo to Go, in the version that ships with [BEE-STEWARD](https://beehave-model.net/bee-steward-is-published/) ([Twiston-Davies et al. 2021](#ref-twiston-davies2021)). It is built on the [Ark](https://github.com/mlange-42/ark) entity component system and reproduces the NetLogo model, including its quirks.

## Quick start

Requires Go 1.26 or later.

```shell
cd go
go run .
```

This command runs the example farm for 365 days and prints a short summary.

| Flag | Meaning | Default |
| --- | --- | --- |
| `-p PATH` | parameter file | `_SYSTEM_Example_Farm_Parameters.csv` in `-d` |
| `-m NAME` | map, foodsources are read from `NAME_Foodsources.txt` | `_SYSTEM_Example_Farm.png` |
| `-d PATH` | folder of the input files | `../netlogo` |
| `-s N` | random seed, 0 = random | 0 |
| `--days N` | days to run, 0 = until extinct | 365 |
| `-o` | write the daily output to `go/daily_output.csv` | off |
| `-f PATH` | write the daily output to `PATH` | off |

```shell
go run . -p ../netlogo/_SYSTEM_Sussex1_Parameters.csv -m _SYSTEM_Sussex1.png   # Sussex landscape
go run . -p my_Parameters.csv -d path/to/inputs -s 3 --days 730 -o             # own files, seed 3, 2 years, output
go run . --help                                                                # all flags
```

go-Bumble-BEEHAVE reads the NetLogo input files unchanged. The parameter file names the species, flower species and habitat files. These files and the foodsources file of the map must lie in the `-d` folder. The parameter file can lie anywhere. Unlike NetLogo, go-Bumble-BEEHAVE stops with an error if the parameter file is missing.

The daily output is a tab-separated file with one row per day. Its columns carry the NetLogo names: the globals of `OutputDailyProc` and the metrics of the validation experiments. The column `ticks` counts the NetLogo ticks (1 on the first day).

A graphical interface is available in [go-Bumble-BEEHAVE-ui](https://github.com/peterpothmann/go-bumblebeehave-ui).

## What the model does

BEE-STEWARD is a research and decision support tool for land management that promotes bumblebee populations. It combines the population model [Bumble-BEEHAVE](https://beehave-model.net/category/bumblebeehave/) ([Becher et al. 2018](#ref-becher2018)) with the landscape module [BEESCOUT](https://beehave-model.net/category/beescout/) ([Becher et al. 2016](#ref-becher2016)). It simulates colonies of six *Bombus* species and the cuckoo bumblebee *Psithyrus* over several years, from queen emergence through foraging and brood rearing to hibernation. The bumblebees forage in a nectar and pollen landscape built from maps. Flower strips and crop rotations can be applied to selected fields.

All credit for the scientific model belongs to the authors of BEE-STEWARD and its component models.

## Two versions

| Version | For whom |
| --- | --- |
| **go-Bumble-BEEHAVE** (this repository) | users who know BEE-STEWARD in NetLogo and need to trace every result back to the NetLogo code. Same quirks, names and structure as NetLogo 5.3.1. |
| **[go-Bumble-BEEHAVE-fast](https://github.com/peterpothmann/go-bumblebeehave-fast)** (in development) | users who learn BEE-STEWARD from scratch or need speed. Quirks fixed, names cleaned up, results may differ from NetLogo. |

## Validation

go-Bumble-BEEHAVE runs the full model. Single runs cannot be compared with NetLogo, because the random number sequences differ. Instead, 100 NetLogo runs give a 5–95 % band per day, and the median of 100 go-Bumble-BEEHAVE runs must lie inside the band on every day. All experiments pass. The NetLogo results are stored in the repository, so NetLogo is not needed to run the tests.

```shell
cd go
go test -short ./...         # unit tests (fast)
go test -timeout 30m ./...   # including the comparison with NetLogo (about 10 minutes)
```

Report with plots: [go/validation/validation-report.md](go/validation/validation-report.md). Experiments and translation steps: [go/validation/README.md](go/validation/README.md). Run time against NetLogo: [go/benchmark/README.md](go/benchmark/README.md).

## How the translation works

1. The NetLogo procedures are annotated in [netlogo/__BEE-STEWARD_RC_ColourVersionMB.nlogo](netlogo/__BEE-STEWARD_RC_ColourVersionMB.nlogo). Every step inside a procedure gets a code such as `[UCOL-02]`.
2. Questionable NetLogo behaviour is recorded in [trans/netlogo-findings.md](trans/netlogo-findings.md) and checked in NetLogo.
3. Each procedure is translated to Go. Every Go system names the codes it translates, and every finding gets a test.
4. go-Bumble-BEEHAVE is compared with NetLogo (see [Validation](#validation)).

## Repository layout

| Folder | Content |
| --- | --- |
| `go/model` | order of the systems in setup and in one day |
| `go/sys` | systems, one per NetLogo procedure |
| `go/comp` | components of the entities (bees, colonies, foodsources, ...) |
| `go/globals` | global state |
| `go/params` | parameters and the reader for NetLogo parameter files |
| `go/util` | functions that mirror NetLogo reporters |
| `go/enum` | castes, stages and activities |
| `go/obs` | observers of the model output |
| `go/validation` | comparison with NetLogo |
| `go/benchmark` | run time of go-Bumble-BEEHAVE and NetLogo |
| `netlogo` | the annotated NetLogo model and its input files |
| `trans` | findings on the NetLogo code |

The layout follows [beecs](https://github.com/mlange-42/beecs).

## References

- <a id="ref-becher2014"></a>Becher MA, Grimm V, Thorbek P, Horn J, Kennedy PJ, Osborne JL (2014) BEEHAVE: a systems model of honeybee colony dynamics and foraging to explore multifactorial causes of colony failure. *Journal of Applied Ecology* 51: 470–482. [doi:10.1111/1365-2664.12222](https://doi.org/10.1111/1365-2664.12222)
- <a id="ref-becher2016"></a>Becher MA, Grimm V, Knapp J, Horn J, Twiston-Davies G, Osborne JL (2016) BEESCOUT: A model of bee scouting behaviour and a software tool for characterizing nectar/pollen landscapes for BEEHAVE. *Ecological Modelling* 340: 126–133. [doi:10.1016/j.ecolmodel.2016.09.013](https://doi.org/10.1016/j.ecolmodel.2016.09.013)
- <a id="ref-becher2018"></a>Becher MA, Twiston-Davies G, Penny TD, Goulson D, Rotheray EL, Osborne JL (2018) Bumble-BEEHAVE: a systems model for exploring multifactorial causes of bumblebee decline at individual, colony, population and community level. *Journal of Applied Ecology* 55: 2790–2801. [doi:10.1111/1365-2664.13165](https://doi.org/10.1111/1365-2664.13165)
- <a id="ref-twiston-davies2021"></a>Twiston-Davies G, Becher MA, Osborne JL (2021) BEE-STEWARD: A research and decision-support software for effective land management to promote bumblebee populations. *Methods in Ecology and Evolution* 12: 1809–1815. [doi:10.1111/2041-210X.13673](https://doi.org/10.1111/2041-210X.13673)

## Related projects

- [BEE-STEWARD](https://beehave-model.net/bee-steward-is-published/): the original NetLogo model.
- [beecs](https://github.com/mlange-42/beecs): the honeybee model [BEEHAVE](https://beehave-model.net/) ([Becher et al. 2014](#ref-becher2014)) in Go with Ark. go-Bumble-BEEHAVE took its layout and several ideas from it.
