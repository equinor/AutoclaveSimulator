# Autoclave Simulator

Python engine for simulating trace-impurity reactions, wall and coupon corrosion,
and wash-water chemistry in a stirred CO2 autoclave. A feed schedule can change
the pressure, temperature, mass flow and impurity concentrations between phases.
The engine provides time series, reaction rates, mass balances and plots without
requiring Streamlit. The web interface lives in
[NeqSim Web](https://github.com/EvenSol/neqsimweb2).

**Screening only.** The kinetic and surface models are empirical, not qualified
design data. The engine uses NeqSim SRK fugacities and, when available,
Span-Wagner CO2 density. Check the reported thermodynamic backend: if NeqSim
cannot run, the engine warns and uses an approximate correlation.

## Install and run

Use Python 3.10 or newer with Java 17+ available to NeqSim (set `JAVA_HOME`
if needed). From a checkout in an activated virtual environment:

```console
python -m pip install -e .
```

This example uses a synthetic feed schedule. Supply your own schedule with
`set_phases()` before `run()`, or use `add_phase()` before `run_experiment()`
with the lower-level reactor API. Neither API supplies a default experiment.

```python
from autoclave_simulator import AutoclaveExperiment, MODEL_LABEL

experiment = AutoclaveExperiment(
    volume_ml=330, mass_flow_g_h=50, diameter_cm=6.5, temp_C=5, pressure_bar=100
)
# Phase start times are hours; feed concentrations are ppm-mol.
experiment.set_phases([(0, {"H2O": 30}), (1, {"H2O": 30, "O2": 2})],
                      termination_hour=2).run()
print(MODEL_LABEL, experiment.exp.model.thermodynamic_backend)
print(experiment.get_values().tail())
```

Optional `CO` (carbon monoxide) and `COS` (carbonyl sulfide) feeds are
nonreacting tracers in ppm-mol. Each appears in the outlet when dosed in
at least one flowing phase. Concentrations follow CSTR mixing and washout
and remain constant during zero-flow holds. Both contribute to impurity
element balances, not reaction rates, carrier properties or rinse chemistry.

## Tests and releases

Run `python -m unittest discover -s tests` after installation.

[releases.py](src/autoclave_simulator/releases.py) owns the model version and
release history. For a release, update `MODEL_VERSION`, preserve the previous
entry with its literal version, and prepend the new entry using `MODEL_VERSION`.
The build takes its version from that same constant. Publish a matching
`vX.Y.Z` Git tag before updating the dependency in NeqSim Web.

## License

Extracted from NeqSim Web under the [Apache License 2.0](LICENSE).
