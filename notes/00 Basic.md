# Recommended Learning Sequence

1. Pandapower design concept
1. Internal data structures
1. Building networks programmatically
1. Running analyses
1. Importing data from ETAP / Smart Electrical
1. Software architecture and project organization
1. Automation and custom engineering workflows

# Pandapower Design Concept

Pandapower is essentially:

> A power system database implemented as Python tables plus analysis engines.

A pandapower network object contains:

- net

This network object stores everything.

1. net.bus
1. net.line
1. net.trafo
1. net.load
1. net.gen 

Then an analysis is performed:

```python
pp.runpp(net)
```

Results appear in:

```python
net.res_bus
net.res_line
net.res_trafo
net.res_bus_sc
```

# Data Structures Used in Pandapower

This is the most important topic.

### The Network Object

```python
net = pp.create_empty_network()
type(net)
```
returns

```code
pandapowerNet
```

which behaves like a dictionary.

```python
net.keys()
```

might show:

```code
bus
line
load
trafo
res_bus
res_line
```

### Pandas DataFrames Everywhere

Pandapower is fundamentally based on Pandas DataFrames.

Example:

```python
print(net.bus)
```
 
Output

| index | name | vn_kv |
|-------|------|-------|
| 0 | Bus1 | 13.8 |
| 1 | Bus2 | 13.8 |

which mean net.bus is actually a pandas.DataFrame object

### Core Tables

**Topology Tables**

1. bus
1. line
1. trafo
1. switch
1. impedance

**Source Tables**

1. ext_grid
1. gen
1. sgen
1. storage

**Load Tables**

1. load
1. motor
1. ward
1. xward

**Result Tables**

1. res_bus
1. res_line
1. res_trafo

created after solving.

### Internal Architecture

Conceptually:

```txt
pandapowerNet
│
├── bus
├── line
├── trafo
├── load
│
├── res_bus
├── res_line
└── res_trafo
```

Everything is just tables connected through indices.

Example:

```txt
bus 4
```

can be referenced by

```python
from_bus=4
to_bus=7
```

inside the line table.

# Importing Data

Example:

```python
bus_df = pd.read_excel("buses.xlsx")
for _, row in bus_df.iterrows():
    pp.create_bus(...)
```

### Recommended Data Import Layer

Don't import directly into pandapower.

Instead:

```txt
Source System
       ↓
Raw Data
       ↓
Canonical Data Model
       ↓
Pandapower
```

Example:

```python
class Bus:
...

class Cable:
...
 
class Transformer:
...
```

Then build the network and creates the pandapower model. This prevents lock-in to ETAP or Smart Electrical.

# Organizing a Pandapower Project

For a professional engineering application, avoid putting everything into one notebook.

Recommended structure:

```txt
power_studies/
│
├── src/
│   ├── models/
│   │
│   ├── importers/
│   │
│   ├── builders/
│   │
│   ├── studies/
│   │
│   ├── reports/
│   │
│   └── utilities/
│
├── data/
│   ├── raw/
│   ├── processed/
│
├── tests/
│
├── notebooks/
│
├── config/
│
└── main.py
```

### Importers

Responsible for:

- ETAP
- Smart Electrical
- Excel
- CSV

Example:

- etap_importer.py
- smart_electrical_importer.py

### Builders

Responsible for constructing the pandapower model.

- network_builder.py

```python
builder.create_buses()
builder.create_lines()
builder.create_transformers()
```

### Studies

Separate each analysis.

- loadflow.py
- shortcircuit.py
- motorstarting.py
- protection.py

For example:

```python
def run_loadflow(net):
    pp.runpp(net)
```

### Reports

Generate:

- Excel
- HTML
- PDF
- Word
- Power BI dataset

using:

- Python
- Pandas
- OpenPyXL
- Plotly
- Jinja2

# Suggested 8-Week Learning Plan

1. Pandapower basics and network model
1. Pandas DataFrames used by pandapower
1. Build industrial system models
1. Load flow and result extraction
1. Short-circuit calculations
1. Import ETAP/Excel data
1. Design reusable software architecture
1. Build a complete engineering application

# What is pandapowerNet?

When you create a network:

```python
import pandapower as pp
net = pp.create_empty_network()
type(net)
```
result

```python
pandapowerNet
```

which behaves similarly to both:
- dict
- object

You can access network components as:

```python
net.bus
net.line
net.load
net["bus"]
net["line"]
```

Internally, both refer to DataFrames.

```python
net.bus.loc[0]
net.bus.query("vn_kv > 10")
net.line.to_excel()
```

### Equipment Tables

**Bus Table**

- net.bus

Important Columns

- index

Every other element references these values.

**Line Table**

- net.line

Key Concept

- from_bus = 1
- to_bus = 2

These aren't names. They're references to rows in:

- net.bus

### Standard Type Libraries

Pandapower has built-in equipment catalogs.

Example:

```python
net.std_types
pp.available_std_types(net)
```
Contains standard:

- Cables
- Transformers
- Overhead lines

Similar to manufacturer libraries.

### Metadata

Network-level properties.

- net.name="Houston Refinery Model"
- net.project = "Project XYZ"
- net.revision = "A"

This is useful when building engineering applications.

# What Actually Happens During a Load Flow?

When you run:

```python
pp.runpp(net)
```

pandapower creates an internal solver representation.

Conceptually:

```txt
pandapower tables
        ↓
conversion
        ↓
PYPOWER format
        ↓
Newton-Raphson solver
        ↓
results
        ↓
res_bus
res_line
res_trafo
```

# Categories of DataFrames

A typical network contains four groups of tables:

```txt
net
│
├── Topology
│   ├── bus
│   ├── line
│   ├── trafo
│   ├── switch
│
├── Equipment
│   ├── load
│   ├── motor
│   ├── gen
│   ├── sgen
│   ├── ext_grid
│
├── Study Objects
│   ├── shunt
│   ├── impedance
│
└── Results
    ├── res_bus
    ├── res_line
    ├── res_trafo
    └── ...
```

```python
import pandapower as pp

net = pp.create_empty_network()
```

## net.bus

The easiest way to see the actual schema in your installation is:

```python
import pandapower as pp
net = pp.create_empty_network()
print(net.bus.columns)
```

Key columns

- index (integer)
- name
- vn_kv
- type
    - b = bus
    - n = node
    - m = muff
- zone
    - user-defined grouping
    - PROCESS
    - UTILITY
    - SUBSTATION
- in_service
- geo

```python
 geo='{"type":"Point","coordinates":[100,200]}'
 ```

- min_vm_pu (minimum acceptable voltage)
- max_vm_pu (maximum acceptable voltage)

These are useful for:

1. Optimal Power Flow (OPF)
1. Voltage compliance checking
1. Planning studies

but are not used by a normal load flow (runpp).

```python
pp.create_bus(
    net,
    vn_kv,
    name=None,
    index=None,
    geodata=None,
    type="b",
    zone=None,
    in_service=True,
    max_vm_pu=nan,
    min_vm_pu=nan,
    coords=None,
    geo=None
)

// bus_hv = index
bus_hv = pp.create_bus(
    net,
    vn_kv=13.8,
    name="Main Bus"
)

// bus_lv = index
bus_lv = pp.create_bus(
    net,
    vn_kv=0.48,
    name="MCC-1"
)
```

### Understanding the Bus Index

The most important field is actually not a column.

It is the DataFrame index which is the bus ID used throughout the network.

### Which Bus Parameters Matter Most?

| Importance |	Column | Why |
|------------|---------|-----|
| 1 | vn_kv	| Required for all studies |
| 2 | index	| Network relationships |
| 3 | name	| Model readability |
| 4 | in_service | Study scenarios |
| 5 | zone | Reporting |
| 6 | max_vm_pu | OPF studies |
| 7 | min_vm_pu | OPF studies |
| 8 | geo | Visualization |

## net.line

For industrial power system modeling, net.line is one of the most important tables because it represents:
- Power cables
- Overhead lines
- Bus ducts
- Impedance-equivalent feeders

The exact columns depend on whether you create the line using a standard type or explicit parameters, but the underlying DataFrame can contain all of the following.

Key columns

- name
- from_bus (index from net.bus)
- to_bus (index from net.bus)
- length_km
- std_type
- parallel
- in_service
- df (derating factor pu)
    - Useful for:
    - High ambient temperature
    - Cable tray derating
    - Grouping factors
- ma_loading_percent (loading limit)
    - Primarily used for:
    - OPF studies
    - Violation reporting
    - Planning studies
    - Not used directly during a standard load flow.
- geo (geographic coordinates)

### Standard Library Information

The references a cable definition stored in:

```python
net.std_types["line"]
```

When using std_type, pandapower automatically populates electrical parameters.

- parallel
- df
- max_loading_percent

### The Explicit Electrical Parameters

When using:

```python
pp.create_line_from_parameters(
    net,
    from_bus=1,
    to_bus=2,
    length_km=0.4,

    r_ohm_per_km=0.124,
    x_ohm_per_km=0.093,

    c_nf_per_km=180,

    max_i_ka=0.6,

    name="MV Feeder"
)
```
additional parameters are used to create the line.

These effectively define the line's electrical model.

- r_ohm_per_km (positive-sequence resistance)
- x_ohm_per_km (positive-sequence reactance)
- c_nf_per_km (capacitance)
    - More important for:
    - Long MV feeders
    - Utility systems
    - Underground cable networks
    - Usually insignificant in small industrial studies.
- g_us_per_km (conductance)
- max_i_ka (continuous current rating)
- r0_ohm_per_km (zero-sequence resistance)
    - Zero-Sequence Parameters
    - These are important if you eventually perform:
    - Ground fault studies
    - Protection studies
    - IEC 60909 calculations
- x0_ohm_per_km (zero-sequence reactance)
- c0_nf_per_km (zero-sequence capacitance)

## net.trafo

Two-winding transformers.

Key columns

- name
- hv_bus
- lv_bus
- sn_mva (transformer rating)
    - sn_mva = 20
    - equivalent : 20 MVA OA
- vn_hv_kv (primary voltage)
- vn_lv_kv (secondary voltage)
- vk_percent (percent impedance)
- vkr_percent (percent resistance)
- pfe_kw (core losses)
- i0_percent (excitation current)
- shift_degree (phase shift)
    - Delta-Wye (30)
    - Wye-Delta (-30)
    - Wye-Wye (0)
    - for load flow studies
- tap_side (tap location)
    - hv
    - lv
- tap_neutral (neutral tab position)
    - depending on manufacturer's numbering scheme.
- tap_min (minimum tap)
- tap_max (maximun tap)
- tap_step_percent (percent step size)
- tap_pos (current tab position)
- parallel (number of transformers)
- df (derating factor)
- in_service
- max_loading_percent (loading limit)
- vector_group (for short-circuit studuies)
    - Dyn1
    - Dyn11
    - YNyn0
    - Yzn0
    - Dd0

```python
pp.create_transformer(...)

pp.create_transformer_from_parameters(
    net,

    hv_bus=0,
    lv_bus=1,

    sn_mva=20,

    vn_hv_kv=138,
    vn_lv_kv=13.8,

    vk_percent=8.5,
    vkr_percent=0.56,

    pfe_kw=18,
    i0_percent=0.25,

    shift_degree=30,

    tap_side="hv",
    tap_neutral=0,
    tap_min=-8,
    tap_max=8,
    tap_step_percent=1.25,
    tap_pos=0
)
```

### Zero-Sequence Parameters

These become important when you start doing detailed IEC 60909 fault studies and relay applications.

- vk0_percent (zero-sequence impedance)
- vkr0_percent (zero-sequence resistance)
- mag0_percent (R/X ratio of zero-sequence magnetizing branch)
- mag0_rx (R/X ratio of zero-sequence magnetizing branch)
- si0_hv_partial (HV-side distribution factor. Used in earth-fault modeling).

## net.load

Constant PQ loads.

- name
- bus
- p_mw (active power)
- q_mvar (reactive power)
- constant_z_percent (Constant impedance portion)
- const_i_percent (Constant current portion)
- sn_mva (rated apparent power)
- scaling (load multiplier)
    - scaling = 0.75
    - P = 0.75 × p_mw
    - Q = 0.75 × q_mvar
- in_service
- type (user-defined type)
- max_p_mw (OPF maximum P)
- min_p_mw (OPF minimum P)
- max_q_mvar (OPF maximum Q)
- min_q_mvar (OPF minimun Q)
- controllable (OPF controllability)

### ZIP Load Modeling

- Z = Constant Impedance
- I = Constant Current
- P = Constant Power

```python
# Lumped MCC Load
pp.create_load(
    net,
    bus=mcc_bus,
    p_mw=3.2,
    q_mvar=1.4,
    name="MCC-A"
)

# Plant Area Load
pp.create_load(
    net,
    bus=swgr_bus,
    p_mw=12.5,
    q_mvar=5.8,
    scaling=0.9,
    type="PROCESS"
)

# ZIP Load
pp.create_load(
    net,
    bus=load_bus,
    p_mw=5,
    q_mvar=2,

    const_z_percent=20,
    const_i_percent=30
)
```

### When Should You Use load vs motor?

Use load for:

- Plant load summaries
- Lumped MCC demand
- Utility demand studies
- General load flow

Use motor for:

- Individual large motors
- Motor starting studies
- Dynamic studies
- Detailed motor analysis

## net.motor

Motor model.

- name
- bus
- pn_mech_mw (rated mechanical output power)
- cos_phi (power factor)
- efficiency_percent (efficiency)
- loading_percent (actual operating load)
- scaling (scaling factor)
- in_service
- rx (R/X ration)
- lrc_pu (locked rotor current)
- vn_kv (motor rated voltage)
- type (user-defined motor type)

```python
pp.create_motor(
    net,
    bus=mcc_bus,

    pn_mech_mw=2.237,

    cos_phi=0.88,

    efficiency_percent=95,

    loading_percent=80,

    lrc_pu=6.0,

    vn_kv=4.16,

    name="COMP-101"
)
```

## net.ext_grid

Represents utility source

- name
- bus
- vm_pu (Voltage setpoint)
- va_degree (Voltage angle)
- in_service
- slack_weight (slack distribution factor. Important when using multiple slack sources.)
- max_p_mw (OPF limit)
- min_p_mw (OPF limit)
- max_q_mvar (OPF limit)
- min _q_mvar (OPF limit)
- s_sc_max_mva (Maximum short-circuit power)
- s_sc_min_mva (Minimum utility short-circuit strength)
- rx_max (Utility X/R ratio)
- rx_min (Minimum fault condition R/X ratio)

```python
import pandapower as pp

net = pp.create_empty_network()

utility_bus = pp.create_bus(
    net,
    vn_kv=138.0,
    name="UTILITY_BUS"
)

pp.create_ext_grid(
    net,
    bus=utility_bus,
    vm_pu=1.02,
    va_degree=0.0,

    s_sc_max_mva=6000,
    s_sc_min_mva=3500,

    rx_max=1/15,
    rx_min=1/15,

    name="ERCOT Utility Source"
)

print(net.ext_grid)
```

## net.gen

Voltage-controlled generator

- Synchronous Generator
- Turbine Generator

Key Columns

- name
- bus
- p_mw (Real power output)
- vm_pu (Voltage regulation setpoint)
- sn_mva (rated MVA)
- scaling (output scaling factor)
- slack (Whether generator acts as slack bus)
- slack_weight (slack sharing factor)
- in_service
- min_p_mw (minimum MW)
- max_p_mw (maximum MW)
- min_q_mvar (minimum MVAR)
- max_q_mvar (maximum MVAR)
- controllable (OPF controllability)
- vn_kv (rated voltage)
- xdss_pu (subtransient reactance)
- rdss_ohm (subtransient resistance)
- cos_phi (rated power factor)

```python
pp.create_gen(
    net,

    bus=gen_bus,

    p_mw=30,

    vm_pu=1.03,

    sn_mva=37.5,

    xdss_pu=0.2,

    rdss_ohm=0.01,

    name="GTG-A"
)
```

### Difference Between ext_grid, gen, and sgen

This is one of the most important concepts in pandapower.

| Element |	Power Flow Bus Type | Controls Voltage? | Typical Use |
|---------|---------------------|-------------------|-------------|
| ext_grid | Slack Bus | Yes |Utility source |
| gen |	PV Bus | Yes | Synchronous generator |
| sgen | PQ Bus | No | Solar, wind, inverter, fixed generation |

## net.sgen

Static generator

- Solar PV
- Battery Inverter
- Wind

Key Columns

- name
- p_mw (active power injection)
- q_mvar (reactive power injection)
- sn_mva (rated MVA)
- scaling (scaling factor)
- type (User classification)
- in_service
- type (user classification)
- current_source (fault model option)
- max_p_mw (OPF limit)
- min_p_mw (OPF limit)
- min_q_mvar (OPF limit)
- min_q_mvar (OPF limit)
- controllable (OPF controllability)
- k (IEC 60909 factor)
- rx (R/X ratio)

### net.switch

net.switch changes network connectivity.

- Circuit breakers
- Load break switches
- Disconnect switches
- Bus tie breakers
- Transformer breakers
- Feeder breakers

Key columns

- name
- bus
- element (connected equipment)
- type (user-defined)
- et (element type)
    - l : line
    - t : transformer
    - t3 : three-winding transformer
    - b : bus-to-bus switch
- closed (swith state)
- z_ohm (switch resistance)
- in_ka (current rating)

```python
pp.create_switch(
    net,

    bus=main_bus,

    element=line_idx,

    et="l",

    closed=True,

    type="CB",

    name="52-FDR-01"
)

pp.create_switch(
    net,

    bus=bus_a,

    element=bus_b,

    et="b",

    closed=False,

    type="CB",

    name="BUS-TIE"
)
```

# Result DataFrames

```python
pp.runpp(net)
```

### net.res_bus

- vm_pu
- va_degree
- p_mw (net active power injection)
- q_mvar (net reactive poer injection)

### net.res_line

- p_from_mw (real power entering from_bus side)
- p_to_mw (real power leaving at to_bus side)
- p_from_mvar
- p_to_mvar
- pl_mw (active power loss)
- i_from_ka (current at from_bus end)
- i_to_ka (current at to_bus end)
- vm_from_pu (voltage at from_bus)
- va_from_degree (voltage angle at from_bus)
- vm_to_pu (voltage at to_bus)
- va_to_degree (voltage angle at to_bus)
- loading_percent

### net.res_trafo

- p_hv_mw (active power at HV side)
- q_hv_mvar (reactive power at HV side)
- p_lv_mw (active power at LV side)
- q_lv_mvar (reactive power at LV side)
- vm_hv_pu (HV-side voltage)
- vm_lv_pu (LV-side voltage)
- va_hv_degree (HV-side angle)
- va_lv_degree (LV-side angle)
- loading_percent
- p_hv_mw (power at high side)
- q_hv_mvar (reactive power at high side)
- i_hv_ka (primary current)
- i_lv_ka (secondary current)

# The 10 DataFrames You Should Master First

| Priority | DataFrame | Purpose |
|----------|-----------|---------|
| 1	| bus | Electrical nodes |
| 2	| line | Cables/feeders |
| 3	| trafo | Transformers |
| 4	| load | Loads |
| 5	| motor | Motors |
| 6	| ext_grid | Utility source |
| 7	| switch | Breakers/disconnects |
| 8	| res_bus | Voltages |
| 9	| res_line | Branch results |
| 10| res_trafo | Transformer results |

# pp.runpp()

The function supports a large number of parameters to control:

- Solver algorithm
- Initialization
- Convergence
- Transformer modeling
- Voltage angles
- Reactive power limits
- Distributed slack
- Performance optimization

## 1. Algorithm Selection

- nr (Newton-Raphson)
- bfsw (Backward Forward Sweep)
- gs (Gauss-Seidel)
- fdbx (Fast Decoupled BX)
- fdxb (Fast Decoupled XB)

```python
pp.runpp(
    net,
    algorithm="bfsw"
)
```

## 2. Transformer Model

```python

# T-model (recommended)
pp.runpp(
    net,
    trafo_model="t"
)

# PI-model
pp.runpp(
    net,
    trafo_model="pi"
)
```

## 3. Voltage Angles

```python
pp.runpp(
    net,
    calculate_voltage_angles=True
)
```

Produces:

- net.res_bus.va_degree

Useful for:

- Transmission systems
- Generator studies
- Utility interconnections

## 4. Reactive Power Limits

```python
pp.runpp(
    net,
    enforce_q_lims=True
)
```

## 5. Maximum Iterations

```python
pp.runpp(
    net,
    max_iteration=30
)
```

## 6. Convergence Tolerance

```python
pp.runpp(
    net,
    tolerance_mva=1e-6
)
```

## 7. Initialization Method

This has a surprisingly large impact.

```python
# default
pp.runpp(
    net,
    init="auto"
)

# Assumes: 
# 1.0 pu voltage, 
# 0 degree angle
pp.runpp(
    net,
    init="flat"
)

# Useful for transmission systems.
pp.runpp(
    net,
    init="dc"
)

# For time-series studies
# Uses previous solution as starting point.
# This can dramatically accelerate repeated simulations.
pp.runpp(
    net,
    init="results"
)
```

## 8. Distributed Slack

Very useful when you have multiple generators.

```python
pp.runpp(
    net,
    distributed_slack=True
)
```

## 9. Connectivity Check

Pandapower automatically identifies islands.

```python
pp.runpp(
    net,
    check_connectivity=True
)
```

## 10. Consider Line Temperature

For temperature-dependent resistance.

```python
pp.runpp(
    net,
    consider_line_temperature=True
)
```

## Realistic Industrial Example

```python
pp.runpp(
    net,

    algorithm="nr",

    trafo_model="t",

    calculate_voltage_angles=True,

    enforce_q_lims=True,

    check_connectivity=True,

    tolerance_mva=1e-8,

    max_iteration=20
)
```

## Time-Series Example

```python
pp.runpp(
    net,
    init="results"
)
```

Because the previous solution is reused:

- Simulation # 1 -> 0.3 sec
- Simulation # 1000 -> 0.02 sec

often dramatically improving performance.

# sc.calc_sc(net)

There are numerous options that control:

- Fault type
- Maximum vs minimum fault case
- Fault location
- Fault impedance
- IEC 60909 methodology
- Peak current calculation
- Thermal current calculation
- Branch current calculation

## Specifies the fault type

```python
sc.calc_sc(
    net,
    fault="3ph"
)
```

- 3ph : Three-phase fault
- 2ph : Phase-to-phase fault
- 1ph : Single-line-to-ground falut

## Selects maximum or minimum fault duty

**Maximum Duty**

```python
sc.calc_sc(
    net,
    case="max"
)
```

- Maximum fault current
- Breaker interrupting duty

**Minimum Duty**

```python
sc.calc_sc(
    net,
    case="min"
)
```

- Relay sensitivity study
- Minimum utility strength
- Maximum impedance

## Calculates peak asymmetrical current

```python
sc.calc_sc(
    net,
    ip=True
)
```

- net.res_bus_sc.ip_ka
- Peak Making Current
- Momentary Current
- Breaker making duty
- Switchgear withstand

## Calculates equivalent thermal current

```python
sc.calc_sc(
    net,
    ith=True
)
```

- net.res_bus_sc.ith_ka
- 1-second thermal duty
- 3-second thermal duty
- Bus bracing
- Cable thermal capability
- Switchgear thermal withstand

## Fault duration.

```python
sc.calc_sc(
    net,
    ith=True,
    tk_s=1.0
)
```

- tk_s=1.0 : 1 second clearing time
- tk_s=0.25 : 250 ms
- tk_s=3.0 : 3 seconds

## Compute fault currents through transformers and lines.

```python
sc.calc_sc(
    net,
    branch_results=True
)
```

- net.res_line_sc
- net.res_trafo_sc

## Calculate fault only at specific buses.

```python
#/ Bus #5 is faulted.
sc.calc_sc(
    net,
    bus=5
)

# Multiple buses:
sc.calc_sc(
    net,
    bus=[3,5,8]
)
```

## Fault resistance.

```python
# 5-ohm ground fault
# instead of a bolted fault.
sc.calc_sc(
    net,
    fault="1ph",
    r_fault_ohm=5
)
```

## Fault reactance.

```python
sc.calc_sc(
    net,
    fault="3ph",
    x_fault_ohm=1
)
```

## Controls numerical solution method.

- inverse_y=True

Produces a full inverse impedance matrix.

## Controls treatment of meshed and radial networks.

- topology="auto" (recommended)
- topology="radial" (pure radial systems)
- topology="meshed" (transmission networks)

## check_connectivity

- check_connectivity=True (recommended)

Ensures islanded portions of the network are handled correctly.

## Typical Industrial Studies

**Breaker Duty Study**

```pythob
sc.calc_sc(
    net,

    fault="3ph",

    case="max",

    ip=True,

    ith=True,

    tk_s=1.0
)
```

- net.res_bus_sc
- ikss_ka
- ip_ka
- ith_ka

**Relay Sensitivity Study**

Equivalent to minimum-fault analysis.

```python
sc.calc_sc(
    net,

    fault="1ph",

    case="min"
)
```

**Feeder Fault Current Study**

```python
sc.calc_sc(
    net,

    fault="3ph",

    case="max",

    branch_results=True
)
```

- net.res_line_sc
- net.res_trafo_sc


## ETAP / SKM Mapping

| ETAP / SKM Term | Pandapower |
|-----------------|------------|
| 3PH Fault | fault="3ph" |
| L-L Fault | fault="2ph" |
| L-G Fault | fault="1ph" |
| Maximum Fault | case="max" |
| Minimum Fault | case="min" |
| Momentary Current | ip=True |
| Thermal Current | ith=True |
| Fault Resistance | r_fault_ohm |
| Fault Reactance | x_fault_ohm |
| Branch Fault Current Report | branch_results=True |

## Result tables

### 1. net.res_bus_sc

- ikss_ka (Initial symmetrical short-circuit current)
- skss_mw (Short-circuit power)
- rk_ohm (Equivalent Thevenin resistance seen from the bus)
- xk_ohm (Equivalent Thevenin reactance)
- ip_ka (Peak asymmetrical current)
    - Momentary Current
    - Peak Current
    - Making Duty
- ith_ka (Equivalent thermal current)
    - depending on tk_s
    - 1-second withstand current
    - 3-second withstand current

### 2. net.res_line_sc

- ikss_from_ka (Fault current from sending end)
- ikss_to_ka (Fault current from receiving end)
- ip_from_ka (Peak current at sending end)
- ip_to_ka (Peak current at receiving end)
- ith_from_ka (Thermal current at sending end)
- ith_to_ka (Thermal current at receiving end)

Useful for:

- Cable duty
- Relay studies
- Breaker interrupting studies

### 3. net.res_trafo_sc

- ikss_hv_ka (Fault current at HV side)
- ikss_lv_ka (Fault current at LV side)
- ip_hv_ka (Peak current HV side)
- ip_lv_ka (Peak current LV side)
- ith_hv_ka (Thermal current HV side)
- ith_lv_ka (Thermal current LV side)

Useful for:

- Transformer fault duty
- Transformer protection
- Current transformer sizing

### 4. net.res_trafo3w_sc

For three-winding transformers only.

Typical columns:

- HV contribution
- MV contribution
- LV contribution

for each winding.