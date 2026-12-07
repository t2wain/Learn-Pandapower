# Conda commands

### Python environment

```shell
conda env list
conda activate elec
conda update --all
```

### Check python packages

```shell
conda config  --show channels 
conda config --show default_channels
conda config --show channel_priority
```
```shell
conda install jupyter
conda install --dry-run pandapower
conda remove <package-name>
conda update <package-name>
conda search pandas
conda list numpy
conda list -n elec numpy
```

# Python commands

### Verify a requirements.txt

```python
pip install --dry-run -r requirements.txt
pip check
pip freeze
```

### Launch Jupyter

```python
jupyter lab
jupyter notebook
```

### Make the conda environment available as a Jupyter kernel

```python
conda activate elec
python -m ipykernel install --user --name elec --display-name "Python (elec)"
```

Now when you open Jupyter, you'll see:

```code
Kernel > Change Kernel > Python (myenv)
```

Verify which Python Jupyter is using

```python
import sys
print(sys.executable)
```

# pandapower

### Verify installation

```python
import pandapower
import pandapower.networks
import pandapower.topology
import pandapower.plotting
import pandapower.converter
import pandapower.estimation
```
```python
import pandapower.test
pandapower.test.run_all_tests()
```

### Examples

```python
import pandapower as pp
# create empty net
net = pp.create_empty_network()

# create buses
b1 = pp.create_bus(net, vn_kv=20., name="Bus 1")
b2 = pp.create_bus(net, vn_kv=0.4, name="Bus 2")
b3 = pp.create_bus(net, vn_kv=0.4, name="Bus 3")

# create bus elements
pp.create_ext_grid(net, bus=b1, vm_pu=1.02, name="Grid Connection")
pp.create_load(net, bus=b3, p_mw=0.1, q_mvar=0.05, name="Load")

# create branch elements
pp.create_transformer(net, hv_bus=b1, lv_bus=b2, std_type="0.4 MVA 20/0.4 kV", name="Trafo")
pp.create_line(net, from_bus=b2, to_bus=b3, length_km=0.1, name="Line",std_type="NAYY 4x50 SE")
```
# Other libraries

- PyPSA
- PowerFlowCore (.NET)
- OpenDSS (COM)

### Recommendations

Use **PyPSA** for

- Load flow
- OPF
- Congestion studies
- Transmission planning
- Renewable integration
- Storage optimization
- Market analysis

Use **pandapower** for

- Short-circuit analysis
- Protection studies
- IEC 60909 calculations
- Relay coordination workflows

Use **OpenDSS** for

- Protection Studies
- Fault Analysis
- Distribution Feeders
- PV Hosting Capacity
- Time-Series DER Studies
- Harmonics
- Utility Distribution Planning

# Learn CIM models:

| Standard | Purpose |
|----------|---------|
| IEC 61970 | Transmission systems and EMS |
| IEC 61968 | Distribution systems and utility integration |
| IEC 62325 | Energy markets |
| IEC 61970-301 | Core CIM information model |
| IEC 61970-552 | CIM XML exchange format |

### Best Topics to Learn First

I would study these CIM classes in this order:

**Foundation**

1. IdentifiedObject
1. Equipment
1. ConductingEquipment
1. Terminal
1. ConnectivityNode

**Network Equipment**

1. ACLineSegment
1. PowerTransformer
1. EnergyConsumer
1. SynchronousMachine
1. Breaker
1. Disconnector

**Topology**

1. Substation
1. VoltageLevel
1. Bay
1. TopologicalNode