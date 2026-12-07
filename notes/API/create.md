
# create.py

## create_empty_network

```python
def create_empty_network(
        name: str = "",
        f_hz: float = 50.,
        sn_mva: float = 1,
        add_stdtypes: bool = True
) -> pandapowerNet:
    """
    This function initializes the pandapower datastructure.

    OPTIONAL:
        **f_hz** (float, 50.) - power system frequency in hertz

        **name** (string, None) - name for the network

        **sn_mva** (float, 1e3) - reference apparent power for per unit system

        **add_stdtypes** (boolean, True) - Includes standard types to net

    OUTPUT:
        **net** (attrdict) - PANDAPOWER attrdict with empty tables:

    EXAMPLE:
        net = create_empty_network()

    """
```

## create_bus

```python
def create_bus(
    net: pandapowerNet,
    vn_kv: float,
    name: Optional[str] = None,
    index: Optional[Int] = None,
    geodata: Optional[tuple[float, float]] = None,
    type: BusType = "b",
    zone: Optional[str] = None,
    in_service: bool = True,
    max_vm_pu: float = nan,
    min_vm_pu: float = nan,
    coords: Optional[list[tuple[float, float]]] = None,
    **kwargs
) -> Int:
    """
    Adds one bus in table net["bus"].

    Buses are the nodes of the network that all other elements connect to.

    INPUT:
        **net** (pandapowerNet) - The pandapower network in which the element is created

        **vn_kv** (float) - The grid voltage level.

    OPTIONAL:
        **name** (string, default None) - the name for this bus

        **index** (int, default None) - Force a specified ID if it is available. If None, the \
            index one higher than the highest already existing index is selected.

        **geodata** ((x,y)-tuple, default None) - coordinates used for plotting

        **type** (string, default "b") - Type of the bus. "n" - node,
        "b" - busbar, "m" - muff

        **zone** (string, None) - grid region

        **in_service** (boolean) - True for in_service or False for out of service

        **max_vm_pu** (float, NAN) - Maximum bus voltage in p.u. - necessary for OPF

        **min_vm_pu** (float, NAN) - Minimum bus voltage in p.u. - necessary for OPF

        **coords** (list (len=2) of tuples (len=2), default None) - busbar coordinates to plot
        the bus with multiple points. coords is typically a list of tuples (start and endpoint of
        the busbar) - Example: [(x1, y1), (x2, y2)]

    OUTPUT:
        **index** (int) - The unique ID of the created element

    EXAMPLE:
        create_bus(net, 20., name="bus1")
    """
```

## create_buses

```python
def create_buses(
    net: pandapowerNet,
    nr_buses: int,
    vn_kv: float | Iterable[float],
    index: Optional[Int] | Iterable[Int] = None,
    name: Optional[Iterable[str]] = None,
    type: BusType | Iterable[BusType] = "b",
    geodata: Optional[Iterable[tuple[float, float]]] = None,
    zone: Optional[str | Iterable[str]] = None,
    in_service: bool | Iterable[bool] = True,
    max_vm_pu: float | Iterable[float] = nan,
    min_vm_pu: float | Iterable[float] = nan,
    coords: Optional[list[list[tuple[float, float]]]] = None,
    **kwargs
) -> npt.NDArray[Int]:
    """
    Adds several buses in table net["bus"] at once.

    Buses are the nodal points of the network that all other elements connect to.

    Input:
        **net** (pandapowerNet) - The pandapower network in which the element is created

        **nr_buses** (int) - The number of buses that is created

        **vn_kv** (float) - The grid voltage level.

    OPTIONAL:
        **name** (list of string, default None) - the name for this bus

        **index** (list of int, default None) - Force specified IDs if available. If None, the indices \
            higher than the highest already existing index are selected.

        **geodata** ((x,y)-tuple or Iterable of (x, y)-tuples with length == nr_buses,
            default None) - coordinates used for plotting

        **type** (string, default "b") - Type of the bus. "n" - auxiliary node,
        "b" - busbar, "m" - muff

        **zone** (string, None) - grid region

        **in_service** (list of boolean) - True for in_service or False for out of service

        **max_vm_pu** (list of float, NAN) - Maximum bus voltage in p.u. - necessary for OPF

        **min_vm_pu** (list of float, NAN) - Minimum bus voltage in p.u. - necessary for OPF

        **coords** (list (len=nr_buses) of list (len=2) of tuples (len=2), default None) - busbar
            coordinates to plot the bus with multiple points. coords is typically a list of tuples
            (start and endpoint of the busbar) - Example for 3 buses:
            [[(x11, y11), (x12, y12)], [(x21, y21), (x22, y22)], [(x31, y31), (x32, y32)]]


    OUTPUT:
        **index** (numpy.ndarray (int)) - The unique indices IDs of the created elements
    """
```

## create_load

```python
def create_load(
    net: pandapowerNet,
    bus: Int,
    p_mw: float,
    q_mvar: float = 0,
    const_z_p_percent: float = 0,
    const_i_p_percent: float = 0,
    const_z_q_percent: float = 0,
    const_i_q_percent: float = 0,
    sn_mva: float = nan,
    name: Optional[str] = None,
    scaling: float = 1.,
    index: Optional[Int] = None,
    in_service: bool = True,
    type: WyeDeltaType = 'wye',
    max_p_mw: float = nan,
    min_p_mw: float = nan,
    max_q_mvar: float = nan,
    min_q_mvar: float = nan,
    controllable: bool | float = nan,
    **kwargs
) -> Int:
    """
    Adds one load in table net["load"].

    All loads are modelled in the consumer system, meaning load is positive and generation is
    negative active power. Please pay attention to the correct signing of the reactive power as
    well.

    INPUT:
        **net** - The net within this load should be created

        **bus** (int) - The bus id to which the load is connected

        **p_mw** (float) - The active power of the load

        - positive value -> load
        - negative value -> generation

    OPTIONAL:
        **q_mvar** (float, default 0) - The reactive power of the load

        **const_z_p_percent** (float, default 0) - percentage of p_mw that will be \
            associated to constant impedance load at rated voltage

        **const_i_p_percent** (float, default 0) - percentage of p_mw that will be \
            associated to constant current load at rated voltage

        **const_z_q_percent** (float, default 0) - percentage of q_mvar that will be \
            associated to constant impedance load at rated voltage

        **const_i_q_percent** (float, default 0) - percentage of q_mvar that will be \
            associated to constant current load at rated voltage

        **sn_mva** (float, default NaN) - Nominal power of the load

        **name** (string, default None) - The name for this load

        **scaling** (float, default 1.) - An OPTIONAL scaling factor.
        Multiplies with p_mw and q_mvar.

        **type** (string, 'wye') -  type variable to classify the load: wye/delta

        **index** (int, None) - Force a specified ID if it is available. If None, the index one \
            higher than the highest already existing index is selected.

        **in_service** (boolean) - True for in_service or False for out of service

        **max_p_mw** (float, default NaN) - Maximum active power load - necessary for controllable \
            loads in for OPF

        **min_p_mw** (float, default NaN) - Minimum active power load - necessary for controllable \
            loads in for OPF

        **max_q_mvar** (float, default NaN) - Maximum reactive power load - necessary for \
            controllable loads in for OPF

        **min_q_mvar** (float, default NaN) - Minimum reactive power load - necessary for \
            controllable loads in OPF

        **controllable** (boolean, default NaN) - States, whether a load is controllable or not. \
            Only respected for OPF; defaults to False if "controllable" column exists in DataFrame

    OUTPUT:
        **index** (int) - The unique ID of the created element

    EXAMPLE:
        create_load(net, bus=0, p_mw=10., q_mvar=2.)

    """
```

## create_loads

```python
def create_loads(
    net: pandapowerNet,
    buses: Sequence,
    p_mw: float | Iterable[float],
    q_mvar: float | Iterable[float] = 0,
    const_z_p_percent: float | Iterable[float] = 0,
    const_i_p_percent: float | Iterable[float] = 0,
    const_z_q_percent: float | Iterable[float] = 0,
    const_i_q_percent: float | Iterable[float] = 0,
    sn_mva: float | Iterable[float] = nan,
    name: Optional[Iterable[str]] = None,
    scaling: float | Iterable[float] = 1.,
    index: Optional[Int] | Iterable[Int]  = None,
    in_service: bool | Iterable[bool] = True,
    type: WyeDeltaType = 'wye',
    max_p_mw: float | Iterable[float] = nan,
    min_p_mw: float | Iterable[float] = nan,
    max_q_mvar: float | Iterable[float] = nan,
    min_q_mvar: float | Iterable[float] = nan,
    controllable: bool | Iterable[bool] | float = nan,
    **kwargs
) -> npt.NDArray[Int]:
    """
    Adds a number of loads in table net["load"].

    All loads are modelled in the consumer system, meaning load is positive and generation is
    negative active power. Please pay attention to the correct signing of the reactive power as
    well.

    INPUT:
        **net** - The net within this load should be created

        **buses** (list of int) - A list of bus ids to which the loads are connected

        **p_mw** (list of floats) - The active power of the loads

        - positive value   -> load
        - negative value  -> generation

    OPTIONAL:
        **q_mvar** (list of floats, default 0) - The reactive power of the loads

        **const_z_p_percent** (list of floats, default 0) - percentage of p_mw that will \
            be associated to constant impedance loads at rated voltage

        **const_i_p_percent** (list of floats, default 0) - percentage of p_mw that will \
            be associated to constant current load at rated voltage

        **const_z_q_percent** (list of floats, default 0) - percentage of q_mvar that will \
            be associated to constant impedance loads at rated voltage

        **const_i_q_percent** (list of floats, default 0) - percentage of q_mvar that will \
            be associated to constant current load at rated voltage

        **sn_mva** (list of floats, default None) - Nominal power of the loads

        **name** (list of strings, default None) - The name for this load

        **scaling** (list of floats, default 1.) - An OPTIONAL scaling factor to be set customly.
        Multiplies with p_mw and q_mvar.

        **type** (string, None) -  type variable to classify the load

        **index** (list of int, None) - Force a specified ID if it is available. If None, the index\
            is set to a range between one higher than the highest already existing index and the \
            length of loads that shall be created.

        **in_service** (list of boolean) - True for in_service or False for out of service

        **max_p_mw** (list of floats, default NaN) - Maximum active power load - necessary for \
            controllable loads in for OPF

        **min_p_mw** (list of floats, default NaN) - Minimum active power load - necessary for \
            controllable loads in for OPF

        **max_q_mvar** (list of floats, default NaN) - Maximum reactive power load - necessary for \
            controllable loads in for OPF

        **min_q_mvar** (list of floats, default NaN) - Minimum reactive power load - necessary for \
            controllable loads in OPF

        **controllable** (list of boolean, default NaN) - States, whether a load is controllable \
            or not. Only respected for OPF
            Defaults to False if "controllable" column exists in DataFrame

    OUTPUT:
        **index** (numpy.ndarray (int)) - The unique IDs of the created elements

    EXAMPLE:
        create_loads(net, buses=[0, 2], p_mw=[10., 5.], q_mvar=[2., 0.])

    """
```

## create_asymmetric_load

```python
def create_asymmetric_load(
    net: pandapowerNet,
    bus: Int,
    p_a_mw: float = 0,
    p_b_mw: float = 0,
    p_c_mw: float = 0,
    q_a_mvar: float = 0,
    q_b_mvar: float = 0,
    q_c_mvar: float = 0,
    sn_mva: float = nan,
    name: Optional[str] = None,
    scaling: float = 1.,
    index: Optional[Int] = None,
    in_service: bool = True,
    type: WyeDeltaType = "wye",
    **kwargs
) -> Int:
    """
    Adds one 3 phase load in table net["asymmetric_load"].

    All loads are modelled in the consumer system, meaning load is positive and generation is
    negative active power. Please pay attention to the correct signing of the reactive power as
    well.

    INPUT:
        **net** - The net within this load should be created

        **bus** (int) - The bus id to which the load is connected

    OPTIONAL:
        **p_a_mw** (float, default 0) - The active power for Phase A load

        **p_b_mw** (float, default 0) - The active power for Phase B load

        **p_c_mw** (float, default 0) - The active power for Phase C load

        **q_a_mvar** float, default 0) - The reactive power for Phase A load

        **q_b_mvar** float, default 0) - The reactive power for Phase B load

        **q_c_mvar** (float, default 0) - The reactive power for Phase C load

        **sn_mva** (float, default: NaN) - Nominal power of the load

        **name** (string, default: None) - The name for this load

        **scaling** (float, default: 1.) - An OPTIONAL scaling factor to be set customly
        Multiplies with p_mw and q_mvar of all phases.

        **type** (string,default: wye) -  type variable to classify three ph load: delta/wye

        **index** (int,default: None) - Force a specified ID if it is available. If None, the index\
            one higher than the highest already existing index is selected.

        **in_service** (boolean) - True for in_service or False for out of service

    OUTPUT:
        **index** (int) - The unique ID of the created element

    EXAMPLE:
        **create_asymmetric_load(net, bus=0, p_c_mw=9., q_c_mvar=1.8)**

    """
```

## create_load_from_cosphi

```python
def create_load_from_cosphi( # no index ?
    net: pandapowerNet,
    bus: Int,
    sn_mva: float,
    cos_phi: float,
    mode: UnderOverExcitedType,
    **kwargs
) -> Int:
    """
    Creates a load element from rated power and power factor cos(phi).

    INPUT:
        **net** - The net within this static generator should be created

        **bus** (int) - The bus id to which the load is connected

        **sn_mva** (float) - rated power of the load

        **cos_phi** (float) - power factor cos_phi

        **mode** (str) - "underexcited" (Q absorption, decreases voltage) or "overexcited"
                         (Q injection, increases voltage)

    OPTIONAL:
        same as in create_load, keyword arguments are passed to the create_load function

    OUTPUT:
        **index** (int) - The unique ID of the created load

    Load elements are modeled from a consumer point of view. Active power will therefore always be
    positive, reactive power will be positive for underexcited behavior (Q absorption, decreases voltage) and negative
    for overexcited behavior (Q injection, increases voltage).
    """
```

## create_sgen

```python
def create_sgen(
    net: pandapowerNet,
    bus: Int,
    p_mw: float,
    q_mvar: float = 0,
    sn_mva: float = nan,
    name: Optional[str] = None,
    index: Optional[Int] = None,
    scaling: float = 1.,
    type: WyeDeltaType= 'wye',
    in_service: bool = True,
    max_p_mw: float = nan,
    min_p_mw: float = nan,
    max_q_mvar: float = nan,
    min_q_mvar: float = nan,
    controllable: bool | float = nan,
    k: float = nan,
    rx: float = nan,
    id_q_capability_characteristic: Optional[int] = None,
    reactive_capability_curve: bool = False,
    curve_style = None,
    current_source: bool = True,
    generator_type: Optional[GeneratorType] = None,
    max_ik_ka: float = nan,
    kappa: float = nan,
    lrc_pu: float = nan,
    **kwargs
) -> Int:
    """
    Adds one static generator in table net["sgen"].

    Static generators are modelled as positive and constant PQ power. This element is used to model
    generators with a constant active and reactive power feed-in. If you want to model a voltage
    controlled generator, use the generator element instead.

    gen, sgen and ext_grid in the grid are modelled in the generator system!
    If you want to model the generation of power, you have to assign a positive active power
    to the generator. Please pay attention to the correct signing of the
    reactive power as well (positive for injection and negative for consumption).

    INPUT:
        **net** - The net within this static generator should be created

        **bus** (int) - The bus id to which the static generator is connected

        **p_mw** (float) - The active power of the static generator  (positive for generation!)

    OPTIONAL:
        **q_mvar** (float, 0) - The reactive power of the sgen

        **sn_mva** (float, None) - Nominal power of the sgen

        **name** (string, None) - The name for this sgen

        **index** (int, None) - Force a specified ID if it is available. If None, the index one \
            higher than the highest already existing index is selected.

        **scaling** (float, 1.) - An optional scaling factor to be set customly.
        Multiplies with p_mw and q_mvar.

        **type** (string, None) -  Three phase Connection type of the static generator: wye/delta

        **in_service** (boolean) - True for in_service or False for out of service

        **max_p_mw** (float, NaN) - Maximum active power injection - necessary for \
            controllable sgens in OPF

        **min_p_mw** (float, NaN) - Minimum active power injection - necessary for \
            controllable sgens in OPF

        **max_q_mvar** (float, NaN) - Maximum reactive power injection - necessary for \
            controllable sgens in OPF

        **min_q_mvar** (float, NaN) - Minimum reactive power injection - necessary for \
            controllable sgens in OPF

        **controllable** (bool, NaN) - Whether this generator is controllable by the optimal \
            powerflow; defaults to False if "controllable" column exists in DataFrame

        **k** (float, NaN) - Ratio of short circuit current to nominal current

        **rx** (float, NaN) - R/X ratio for short circuit impedance. Only relevant if type is \
            specified as motor so that sgen is treated as asynchronous motor. Relevant for \
            short-circuit calculation for all generator types

        **reactive_capability_curve** (bool, False) - True if both the id_q_capability_characteristic and the \
            curve style are present in the generator

        **id_q_capability_characteristic** (int, None) - references the index of the characteristic from the \
            net.q_capability_characteristic table (id_q_capability_curve column)

        **curve_style** (string, None) - The curve style of the generator represents the relationship \
            between active power (P) and reactive power (Q). It indicates whether the reactive power remains \
            constant as the active power changes or varies dynamically in response to it, \
            e.g. "straightLineYValues" and "constantYValue"

        **generator_type** (str, None) - can be one of "current_source" \
            (full size converter), "async" (asynchronous generator), or "async_doubly_fed"\
            (doubly fed asynchronous generator, DFIG). Represents the type of the static \
            generator in the context of the short-circuit calculations of wind power station units. \
            If None, other short-circuit-related parameters are not set

        **lrc_pu** (float, nan) - locked rotor current in relation to the rated generator \
            current. Relevant if the generator_type is "async".

        **max_ik_ka** (float, nan) - the highest instantaneous short-circuit value in case \
            of a three-phase short-circuit (provided by the manufacturer). Relevant if the \
            generator_type is "async_doubly_fed".

        **kappa** (float, nan) - the factor for the calculation of the peak short-circuit \
            current, referred to the high-voltage side (provided by the manufacturer). \
            Relevant if the generator_type is "async_doubly_fed". \
            If the superposition method is used (use_pre_fault_voltage=True), this parameter \
            is used to pass through the max. current limit of the machine in p.u.

        **current_source** (bool, True) - Model this sgen as a current source during short-\
            circuit calculations; useful in some cases, for example the simulation of full-\
            size converters per IEC 60909-0:2016.

    OUTPUT:
        **index** (int) - The unique ID of the created sgen

    EXAMPLE:
        create_sgen(net, 1, p_mw=120)

    """
```

## create_sgens

```python
def create_sgens(
    net: pandapowerNet,
    buses: Sequence,
    p_mw: float | Iterable[float],
    q_mvar: float | Iterable[float] = 0,
    sn_mva: float | Iterable[float] = nan,
    name: Optional[Iterable[str]] = None,
    index: Optional[Int] | Iterable[Int] = None,
    scaling: float | Iterable[float] = 1.,
    type: WyeDeltaType = 'wye',
    in_service: bool | Iterable[bool] = True,
    max_p_mw: float | Iterable[float] = nan,
    min_p_mw: float | Iterable[float] = nan,
    max_q_mvar: float | Iterable[float] = nan,
    min_q_mvar: float | Iterable[float] = nan,
    controllable: bool | Iterable[bool] | float = nan,
    k: float | Iterable[float] = nan,
    rx: float = nan,
    id_q_capability_characteristic: Optional[Int] | Iterable[Int] = None,
    reactive_capability_curve: bool | Iterable[bool] = False,
    curve_style: Optional[str] | Optional[Iterable[str]] = None,
    current_source: bool | Iterable[bool] = True,
    generator_type: GeneratorType = "current_source",
    max_ik_ka: float = nan,
    kappa: float = nan,
    lrc_pu: float = nan,
    **kwargs
) -> npt.NDArray[Int]:
    """
    Adds a number of sgens in table net["sgen"].

    Static generators are modelled as positive and constant PQ power. This element is used to model
    generators with a constant active and reactive power feed-in. If you want to model a voltage
    controlled generator, use the generator element instead.

    INPUT:
        **net** - The net within this load should be created

        **buses** (list of int) - A list of bus ids to which the loads are connected

    OPTIONAL:

        **p_mw** (list of floats) - The active power of the sgens

             - positive value   -> generation
             - negative value  -> load

        **q_mvar** (list of floats, default 0) - The reactive power of the sgens

        **sn_mva** (list of floats, default None) - Nominal power of the sgens

        **name** (list of strings, default None) - The name for this sgen

        **scaling** (list of floats, default 1.) - An OPTIONAL scaling factor to be set customly.
        Multiplies with p_mw and q_mvar.

        **type** (string, None) -  type variable to classify the sgen

        **index** (list of int, None) - Force a specified ID if it is available. If None, the index\
             is set to a range between one higher than the highest already existing index and the \
             length of sgens that shall be created.

        **in_service** (list of boolean) - True for in_service or False for out of service

        **max_p_mw** (list of floats, default NaN) - Maximum active power sgen - necessary for \
             controllable sgens in for OPF

        **min_p_mw** (list of floats, default NaN) - Minimum active power sgen - necessary for \
             controllable sgens in for OPF

        **max_q_mvar** (list of floats, default NaN) - Maximum reactive power sgen - necessary for \
             controllable sgens in for OPF

        **min_q_mvar** (list of floats, default NaN) - Minimum reactive power sgen - necessary for \
             controllable sgens in OPF

        **controllable** (list of boolean, default NaN) - States, whether a sgen is controllable \
             or not. Only respected for OPF. Defaults to False if "controllable" column exists in DataFrame

        **k** (list of floats, None) - Ratio of nominal current to short circuit current

        **rx** (float, NaN) - R/X ratio for short circuit impedance. Only relevant if type is \
            specified as motor so that sgen is treated as asynchronous motor. Relevant for \
            short-circuit calculation for all generator types

        **reactive_capability_curve** (list of bools, False) - True if both the id_q_capability_characteristic \
            and the curve style are present in the generator.

        **id_q_capability_characteristic** (list of ints, None) - references the index of the characteristic \
            from the lookup table net.q_capability_characteristic e.g. 0, 1, 2, 3

        **curve_style** (list of strings, None) - The curve style of the generator represents the relationship \
           between active power (P) and reactive power (Q). It indicates whether the reactive power remains \
           constant as the active power changes or varies dynamically in response to it.
           e.g. "straightLineYValues" and "constantYValue"

        **generator_type** (list of strings, "current_source") - can be one of "current_source" \
            (full size converter), "async" (asynchronous generator), or "async_doubly_fed"\
            (doubly fed asynchronous generator, DFIG). Represents the type of the static \
            generator in the context of the short-circuit calculations of wind power station units

        **lrc_pu** (list of float, nan) - locked rotor current in relation to the rated generator \
            current. Relevant if the generator_type is "async".

        **max_ik_ka** (list of float, nan) - the highest instantaneous short-circuit value in case \
            of a three-phase short-circuit (provided by the manufacturer). Relevant if the \
            generator_type is "async_doubly_fed".

        **kappa** (list of float, nan) - the factor for the calculation of the peak short-circuit \
            current, referred to the high-voltage side (provided by the manufacturer). \
            Relevant if the generator_type is "async_doubly_fed".

        **current_source** (list of bool, True) - Model this sgen as a current source during short-\
            circuit calculations; useful in some cases, for example the simulation of full-\
            size converters per IEC 60909-0:2016.

    OUTPUT:
        **index** (int) - The unique IDs of the created elements

    EXAMPLE:
        create_sgens(net, buses=[0, 2], p_mw=[10., 5.], q_mvar=[2., 0.])

    """
```

## create_asymmetric_sgen

```python
def create_asymmetric_sgen(
    net: pandapowerNet,
    bus: Int,
    p_a_mw: float = 0,
    p_b_mw: float = 0,
    p_c_mw: float = 0,
    q_a_mvar: float = 0,
    q_b_mvar: float = 0,
    q_c_mvar: float = 0,
    sn_mva: float = nan,
    name: Optional[str] = None,
    index: Optional[Int] = None,
    scaling: float = 1.,
    type: WyeDeltaType = 'wye',
    in_service: bool = True,
    **kwargs
) -> Int:
    """

    Adds one static generator in table net["asymmetric_sgen"].

    Static generators are modelled as negative  PQ loads. This element is used to model generators
    with a constant active and reactive power feed-in. Positive active power means generation.

    INPUT:
        **net** - The net within this static generator should be created

        **bus** (int) - The bus id to which the static generator is connected

    OPTIONAL:

        **p_a_mw** (float, default 0) - The active power of the static generator : Phase A

        **p_b_mw** (float, default 0) - The active power of the static generator : Phase B

        **p_c_mw** (float, default 0) - The active power of the static generator : Phase C

        **q_a_mvar** (float, default 0) - The reactive power of the sgen : Phase A

        **q_b_mvar** (float, default 0) - The reactive power of the sgen : Phase B

        **q_c_mvar** (float, default 0) - The reactive power of the sgen : Phase C

        **sn_mva** (float, default None) - Nominal power of the sgen

        **name** (string, default None) - The name for this sgen

        **index** (int, None) - Force a specified ID if it is available. If None, the index one \
            higher than the highest already existing index is selected.

        **scaling** (float, 1.) - An OPTIONAL scaling factor to be set customly.
        Multiplies with p_mw and q_mvar of all phases.

        **type** (string, 'wye') -  Three phase Connection type of the static generator: wye/delta

        **in_service** (boolean) - True for in_service or False for out of service

    OUTPUT:
        **index** (int) - The unique ID of the created sgen

    EXAMPLE:
        create_asymmetric_sgen(net, 1, p_b_mw=0.12)

    """
```

## create_sgen_from_cosphi

```python
def create_sgen_from_cosphi( # no index ?
        net: pandapowerNet,
        bus: Int,
        sn_mva: float,
        cos_phi: float,
        mode: UnderOverExcitedType,
        **kwargs,
) -> Int:
    """
    Creates an sgen element from rated power and power factor cos(phi).

    INPUT:
        **net** - The net within this static generator should be created

        **bus** (int) - The bus id to which the static generator is connected

        **sn_mva** (float) - rated power of the generator

        **cos_phi** (float) - power factor cos_phi

        **mode** (str) - "underexcited" (Q absorption, decreases voltage) or "overexcited" \
                         (Q injection, increases voltage)

    OUTPUT:
        **index** (int) - The unique ID of the created sgen

    gen, sgen, and ext_grid are modelled in the generator point of view. Active power
    will therefore be positive for generation, and reactive power will be negative for
    underexcited behavior (Q absorption, decreases voltage) and
    positive for overexcited behavior (Q injection, increases voltage).
    """
```

## create_storage

```python
def create_storage(
    net: pandapowerNet,
    bus: Int,
    p_mw: float,
    max_e_mwh: float,
    q_mvar: float = 0,
    sn_mva: float = nan,
    soc_percent: float = nan,
    min_e_mwh: float = 0.0,
    name: Optional[str] = None,
    index: Optional[Int] = None,
    scaling: float = 1.,
    type: Optional[str] = None,
    in_service: bool = True,
    max_p_mw: float = nan,
    min_p_mw: float = nan,
    max_q_mvar: float = nan,
    min_q_mvar: float = nan,
    controllable: bool | float = nan,
    **kwargs
) -> Int:
    """
    Adds a storage to the network.

    In order to simulate a storage system it is possible to use sgens or loads to model the
    discharging or charging state. The power of a storage can be positive or negative, so the use
    of either a sgen or a load is (per definition of the elements) not correct.
    To overcome this issue, a storage element can be created.

    As pandapower is not a time dependent simulation tool and there is no time domain parameter in
    default power flow calculations, the state of charge (SOC) is not updated during any power flow
    calculation.
    The implementation of energy content related parameters in the storage element allows to create
    customized, time dependent simulations by running several power flow calculations and updating
    variables manually.

    INPUT:
        **net** - The net within this storage should be created

        **bus** (int) - The bus id to which the storage is connected

        **p_mw** (float) - The momentary active power of the storage \
            (positive for charging, negative for discharging)

        **max_e_mwh** (float) - The maximum energy content of the storage \
            (maximum charge level)

    OPTIONAL:
        **q_mvar** (float, default 0) - The reactive power of the storage

        **sn_mva** (float, default NaN) - Nominal power of the storage

        **soc_percent** (float, NaN) - The state of charge of the storage

        **min_e_mwh** (float, 0) - The minimum energy content of the storage \
            (minimum charge level)

        **name** (string, default None) - The name for this storage

        **index** (int, None) - Force a specified ID if it is available. If None, the index one \
            higher than the highest already existing index is selected.

        **scaling** (float, 1.) - An OPTIONAL scaling factor to be set customly.
        Multiplies with p_mw and q_mvar.

        **type** (string, None) -  type variable to classify the storage

        **in_service** (boolean) - True for in_service or False for out of service

        **max_p_mw** (float, NaN) - Maximum active power injection - necessary for a \
            controllable storage in OPF

        **min_p_mw** (float, NaN) - Minimum active power injection - necessary for a \
            controllable storage in OPF

        **max_q_mvar** (float, NaN) - Maximum reactive power injection - necessary for a \
            controllable storage in OPF

        **min_q_mvar** (float, NaN) - Minimum reactive power injection - necessary for a \
            controllable storage in OPF

        **controllable** (bool, NaN) - Whether this storage is controllable by the optimal \
            powerflow; defaults to False if "controllable" column exists in DataFrame

    OUTPUT:
        **index** (int) - The unique ID of the created storage

    EXAMPLE:
        create_storage(net, 1, p_mw=-30, max_e_mwh=60, soc_percent=1.0, min_e_mwh=5)

    """
```

## create_storages

```python
def create_storages(
    net: pandapowerNet,
    buses: Sequence,
    p_mw: float | Iterable[float],
    max_e_mwh: float | Iterable[float],
    q_mvar: float | Iterable[float] = 0,
    sn_mva: float | Iterable[float] = nan,
    soc_percent: float | Iterable[float] = nan,
    min_e_mwh: float | Iterable[float] = 0.0,
    name: Optional[Iterable[str]] = None,
    index: Optional[Int] | Iterable[Int]  = None,
    scaling: float | Iterable[float] = 1.,
    type: Optional[str | Iterable[str]] = None,
    in_service: bool | Iterable[bool] = True,
    max_p_mw: float | Iterable[float] = nan,
    min_p_mw: float | Iterable[float] = nan,
    max_q_mvar: float | Iterable[float] = nan,
    min_q_mvar: float | Iterable[float] = nan,
    controllable: bool | Iterable[bool] | float = nan,
    **kwargs
) -> npt.NDArray[Int]:
    """
    Adds storages to the network.

    In order to simulate a storage system it is possible to use sgens or loads to model the
    discharging or charging state. The power of a storage can be positive or negative, so the use
    of either a sgen or a load is (per definition of the elements) not correct.
    To overcome this issue, a storage element can be created.

    As pandapower is not a time dependent simulation tool and there is no time domain parameter in
    default power flow calculations, the state of charge (SOC) is not updated during any power flow
    calculation.
    The implementation of energy content related parameters in the storage element allows to create
    customized, time dependent simulations by running several power flow calculations and updating
    variables manually.

    INPUT:
        **net** - The net within this storage should be created

        **buses** (list of int) - The bus ids to which the generators are connected

        **p_mw** (list of float) - The momentary active power of the storage \
            (positive for charging, negative for discharging)

        **max_e_mwh** (list of float) - The maximum energy content of the storage \
            (maximum charge level)

    OPTIONAL:
        **q_mvar** (list of float, default 0) - The reactive power of the storage

        **sn_mva** (list of float, default NaN) - Nominal power of the storage

        **soc_percent** (list of float, NaN) - The state of charge of the storage

        **min_e_mwh** (list of float, 0) - The minimum energy content of the storage \
            (minimum charge level)

        **name** (list of string, default None) - The name for this storage

        **index** (list of int, None) - Force a specified ID if it is available. If None, the index one \
            higher than the highest already existing index is selected.

        **scaling** (list of float, 1.) - An OPTIONAL scaling factor to be set customly.
        Multiplies with p_mw and q_mvar.

        **type** (list of string, None) -  type variable to classify the storage

        **in_service** (list of boolean, default True) - True for in_service or False for out of service

        **max_p_mw** (list of float, NaN) - Maximum active power injection - necessary for a \
            controllable storage in OPF

        **min_p_mw** (list of float, NaN) - Minimum active power injection - necessary for a \
            controllable storage in OPF

        **max_q_mvar** (list of float, NaN) - Maximum reactive power injection - necessary for a \
            controllable storage in OPF

        **min_q_mvar** (list of float, NaN) - Minimum reactive power injection - necessary for a \
            controllable storage in OPF

        **controllable** (list of bool, NaN) - Whether this storage is controllable by the optimal \
            powerflow; defaults to False if "controllable" column exists in DataFrame

    OUTPUT:
        **index** (int) - The unique ID of the created storage

    EXAMPLE:
        create_storage(net, 1, p_mw=-30, max_e_mwh=60, soc_percent=1.0, min_e_mwh=5)

    """
```

## create_gen

```python
def create_gen(
    net: pandapowerNet,
    bus: Int,
    p_mw: float,
    vm_pu: float = 1.,
    sn_mva: float = nan,
    name: Optional[str] = None,
    index: Optional[Int] = None,
    max_q_mvar: float = nan,
    min_q_mvar: float = nan,
    min_p_mw: float = nan,
    max_p_mw: float = nan,
    min_vm_pu: float = nan,
    max_vm_pu: float = nan,
    scaling: float = 1.,
    type: Optional[str] = None,
    slack: bool = False,
    id_q_capability_characteristic: Optional[int] = None,
    reactive_capability_curve: bool = False,
    curve_style: Optional[str] = None,
    controllable: bool | float = nan,
    vn_kv: float = nan,
    xdss_pu: float = nan,
    rdss_ohm: float = nan,
    cos_phi: float = nan,
    pg_percent: float = nan,
    power_station_trafo: int | float = nan,
    in_service: bool = True,
    slack_weight: float = 0.0,
    **kwargs
) -> Int:
    """
    Adds a generator to the network.

    Generators are always modelled as voltage controlled PV nodes, which is why the input parameter
    is active power and a voltage set point. If you want to model a generator as PQ load with fixed
    reactive power and variable voltage, please use a static generator instead.

    INPUT:
        **net** - The net within this generator should be created

        **bus** (int) - The bus id to which the generator is connected

        **p_mw** (float) - The active power of the generator (positive for generation!)

    OPTIONAL:
        **vm_pu** (float, default 0) - The voltage set point of the generator.

        **sn_mva** (float, NaN) - Nominal power of the generator

        **name** (string, None) - The name for this generator

        **index** (int, None) - Force a specified ID if it is available. If None, the index one \
            higher than the highest already existing index is selected.

        **scaling** (float, 1.0) - scaling factor applying to the active power of the generator

        **type** (string, None) - type variable to classify generators

        **slack** (bool, False) - flag that sets the generator as slack if True

        **reactive_capability_curve** (bool, False) - True if both the id_q_capability_characteristic and the \
            curve style are present in the generator

        **id_q_capability_characteristic** (int, None) - references the index of the characteristic from \
            the net.q_capability_characteristic table (id_q_capability_curve column)

        **curve_style** (string, None) - The curve style of the generator represents the relationship \
            between active power (P) and reactive power (Q). It indicates whether the reactive power remains \
            constant as the active power changes or varies dynamically in response to it, \
            e.g. "straightLineYValues" and "constantYValue".

        **controllable** (bool, NaN) - True: p_mw, q_mvar and vm_pu limits are enforced for this \
                generator in OPF; False: p_mw and vm_pu set points are enforced and *limits are ignored*. \
                Defaults to True if "controllable" column exists in DataFrame.

        **slack_weight** (float, default 0.0) - Contribution factor for distributed slack power \
            flow calculation (active power balancing)

        **vn_kv** (float, NaN) - Rated voltage of the generator for short-circuit calculation

        **xdss_pu** (float, NaN) - Subtransient generator reactance for short-circuit calculation

        **rdss_ohm** (float, NaN) - Subtransient generator resistance for short-circuit calculation

        **cos_phi** (float, NaN) - Rated cosine phi of the generator for short-circuit calculation

        **pg_percent** (float, NaN) - Rated pg (voltage control range) of the generator for \
            short-circuit calculation

        **power_station_trafo** (int, None) - Index of the power station transformer for \
            short-circuit calculation

        **in_service** (bool, True) - True for in_service or False for out of service

        **max_p_mw** (float, default NaN) - Maximum active power injection - necessary for OPF

        **min_p_mw** (float, default NaN) - Minimum active power injection - necessary for OPF

        **max_q_mvar** (float, default NaN) - Maximum reactive power injection - necessary for OPF

        **min_q_mvar** (float, default NaN) - Minimum reactive power injection - necessary for OPF

        **min_vm_pu** (float, default NaN) - Minimum voltage magnitude. If not set, the bus voltage \
                                             limit is taken - necessary for OPF.

        **max_vm_pu** (float, default NaN) - Maximum voltage magnitude. If not set, the bus voltage \
                                             limit is taken - necessary for OPF

    OUTPUT:
        **index** (int) - The unique ID of the created generator

    EXAMPLE:
        create_gen(net, 1, p_mw=120, vm_pu=1.02)

    """
```

## create_gens

```python
def create_gens(
    net: pandapowerNet,
    buses: Sequence,
    p_mw: float | Iterable[float],
    vm_pu: float | Iterable[float] = 1.,
    sn_mva: float | Iterable[float] = nan,
    name: Optional[Iterable[str]] = None,
    index: Optional[Int] | Iterable[Int] = None,
    max_q_mvar: float | Iterable[float] = nan,
    min_q_mvar: float | Iterable[float] = nan,
    min_p_mw: float | Iterable[float] = nan,
    max_p_mw: float | Iterable[float] = nan,
    min_vm_pu: float | Iterable[float] = nan,
    max_vm_pu: float | Iterable[float] = nan,
    scaling: float | Iterable[float] = 1.,
    type: Optional[str | Iterable[str]] = None,
    slack: bool | Iterable[bool] = False,
    id_q_capability_characteristic: Optional[Int] | Iterable[Int] = None,
    reactive_capability_curve: bool | Iterable[bool] = False,
    curve_style: Optional[str] | Optional[Iterable[str]] = None,
    controllable: bool | float = nan,
    vn_kv: float | Iterable[float] = nan,
    xdss_pu: float | Iterable[float] = nan,
    rdss_ohm: float | Iterable[float] = nan,
    cos_phi: float | Iterable[float] = nan,
    pg_percent: float = nan,
    power_station_trafo: int | float = nan,
    in_service: bool = True,
    slack_weight: float = 0.0,
    **kwargs
) -> npt.NDArray[Int]:
    """
    Adds generators to the specified buses network.

    Generators are always modelled as voltage controlled PV nodes, which is why the input parameter
    is active power and a voltage set point. If you want to model a generator as PQ load with fixed
    reactive power and variable voltage, please use a static generator instead.

    INPUT:
        **net** - The net within this generator should be created

        **buses** (list of int) - The bus ids to which the generators are connected

        **p_mw** (list of float) - The active power of the generator (positive for generation!)

    OPTIONAL:
        **vm_pu** (list of float, default 1) - The voltage set point of the generator.

        **sn_mva** (list of float, NaN) - Nominal power of the generator

        **name** (list of string, None) - The name for this generator

        **index** (list of int, None) - Force a specified ID if it is available. If None, the index\
            one higher than the highest already existing index is selected.

        **scaling** (list of float, 1.0) - scaling factor which for the active power of the\
            generator

        **type** (list of string, None) - type variable to classify generators

        **reactive_capability_curve** (list of bools, False) - True if both the id_q_capability_characteristic and
        the curve style are present in the generator.

        **id_q_capability_characteristic** (list of ints, None) - references the index of the characteristic from
            the lookup table net.q_capability_characteristic e.g. 0, 1, 2, 3

        **curve_style** (list of strings, None) - The curve style of the generator represents the relationship \
        between active power (P) and reactive power (Q). It indicates whether the reactive power remains \
        constant as the active power changes or varies dynamically in response to it.
        e.g. "straightLineYValues" and "constantYValue"

        **controllable** (list of bool, NaN) - True: p_mw, q_mvar and vm_pu limits are enforced for this \
                                       generator in OPF
                                       False: p_mw and vm_pu set points are enforced and \
                                       *limits are ignored*.
                                       defaults to True if "controllable" column exists in DataFrame
        powerflow

        **vn_kv** (list of float, NaN) - Rated voltage of the generator for short-circuit \
            calculation

        **xdss_pu** (list of float, NaN) - Subtransient generator reactance for short-circuit \
            calculation

        **rdss_ohm** (list of float, NaN) - Subtransient generator resistance for short-circuit \
            calculation

        **cos_phi** (list of float, NaN) - Rated cosine phi of the generator for short-circuit \
            calculation

        **pg_percent** (list of float, NaN) - Rated pg (voltage control range) of the generator for \
            short-circuit calculation

        **power_station_trafo** (list of int, NaN) - Index of the power station transformer for \
            short-circuit calculation

        **in_service** (list of bool, True) - True for in_service or False for out of service

        **slack_weight** (list of float, default 0.0) - Contribution factor for distributed slack power \
            flow calculation (active power balancing)

        **max_p_mw** (list of float, default NaN) - Maximum active power injection - necessary for\
            OPF

        **min_p_mw** (list of float, default NaN) - Minimum active power injection - necessary for \
            OPF

        **max_q_mvar** (list of float, default NaN) - Maximum reactive power injection - necessary\
            for OPF

        **min_q_mvar** (list of float, default NaN) - Minimum reactive power injection - necessary \
            for OPF

        **min_vm_pu** (list of float, default NaN) - Minimum voltage magnitude. If not set the \
                                                     bus voltage limit is taken.
                                                   - necessary for OPF.

        **max_vm_pu** (list of float, default NaN) - Maximum voltage magnitude. If not set the bus\
                                                      voltage limit is taken.
                                                    - necessary for OPF

    OUTPUT:
        **index** (int) - The unique ID of the created generator

    EXAMPLE:
        create_gens(net, [1, 2], p_mw=[120, 100], vm_pu=[1.02, 0.99])

    """
```

## create_motor

```python
def create_motor(
    net: pandapowerNet,
    bus: Int,
    pn_mech_mw: float,
    cos_phi: float,
    efficiency_percent: float = 100.,
    loading_percent: float = 100.,
    name: Optional[str] = None,
    lrc_pu: float = nan,
    scaling: float = 1.0,
    vn_kv: float = nan,
    rx: float = nan,
    index: Optional[Int] = None,
    in_service: bool = True,
    cos_phi_n: float = nan,
    efficiency_n_percent: float = nan,
    **kwargs
) -> Int:
    """
    Adds a motor to the network.


    INPUT:
        **net** - The net within this motor should be created

        **bus** (int) - The bus id to which the motor is connected

        **pn_mech_mw** (float) - Mechanical rated power of the motor

        **cos_phi** (float, nan) - cosine phi at current operating point

    OPTIONAL:

        **name** (string, None) - The name for this motor

        **efficiency_percent** (float, 100) - Efficiency in percent at current operating point

        **loading_percent** (float, 100) - The mechanical loading in percentage of the rated \
            mechanical power

        **scaling** (float, 1.0) - scaling factor which for the active power of the motor

        **cos_phi_n** (float, nan) - cosine phi at rated power of the motor for short-circuit \
            calculation

        **efficiency_n_percent** (float, 100) - Efficiency in percent at rated power for \
            short-circuit calculation

        **lrc_pu** (float, nan) - locked rotor current in relation to the rated motor current

        **rx** (float, nan) - R/X ratio of the motor for short-circuit calculation.

        **vn_kv** (float, NaN) - Rated voltage of the motor for short-circuit calculation

        **in_service** (bool, True) - True for in_service or False for out of service

        **index** (int, None) - Force a specified ID if it is available. If None, the index one \
            higher than the highest already existing index is selected.

    OUTPUT:
        **index** (int) - The unique ID of the created motor

    EXAMPLE:
        create_motor(net, 1, pn_mech_mw=0.120, cos_ph=0.9, vn_kv=0.6, efficiency_percent=90, \
                     loading_percent=40, lrc_pu=6.0)

    """
```

## create_ext_grid

```python
def create_ext_grid(
    net: pandapowerNet,
    bus: Int,
    vm_pu: float = 1.0,
    va_degree: float = 0.,
    name: Optional[str] = None,
    in_service: bool = True,
    s_sc_max_mva: float = nan,
    s_sc_min_mva: float = nan,
    rx_max: float = nan,
    rx_min: float = nan,
    max_p_mw: float = nan,
    min_p_mw: float = nan,
    max_q_mvar: float = nan,
    min_q_mvar: float = nan,
    index: Optional[Int] = None,
    r0x0_max: float = nan,
    x0x_max: float = nan,
    controllable: bool | float = nan,
    slack_weight: float = 1.0,
    **kwargs
) -> Int:
    """
    Creates an external grid connection.

    External grids represent the higher level power grid connection and are modelled as the slack
    bus in the power flow calculation.

    INPUT:
        **net** - pandapower network

        **bus** (int) - bus where the slack is connected

    OPTIONAL:
        **vm_pu** (float, default 1.0) - voltage at the slack node in per unit

        **va_degree** (float, default 0.) - voltage angle at the slack node in degrees*

        **name** (string, default None) - name of the external grid

        **in_service** (boolean) - True for in_service or False for out of service

        **s_sc_max_mva** (float, NaN) - maximum short circuit apparent power to calculate internal \
            impedance of ext_grid for short circuit calculations

        **s_sc_min_mva** (float, NaN) - minimum short circuit apparent power to calculate internal \
            impedance of ext_grid for short circuit calculations

        **rx_max** (float, NaN) - maximum R/X-ratio to calculate internal impedance of ext_grid \
            for short circuit calculations

        **rx_min** (float, NaN) - minimum R/X-ratio to calculate internal impedance of ext_grid \
            for short circuit calculations

        **max_p_mw** (float, NaN) - Maximum active power injection. Only respected for OPF

        **min_p_mw** (float, NaN) - Minimum active power injection. Only respected for OPF

        **max_q_mvar** (float, NaN) - Maximum reactive power injection. Only respected for OPF

        **min_q_mvar** (float, NaN) - Minimum reactive power injection. Only respected for OPF

        **r0x0_max** (float, NaN) - maximum R/X-ratio to calculate Zero sequence
            internal impedance of ext_grid

        **x0x_max** (float, NaN) - maximum X0/X-ratio to calculate Zero sequence
            internal impedance of ext_grid

        **slack_weight** (float, default 1.0) - Contribution factor for distributed slack power flow calculation \
            (active power balancing)

        **controllable** (bool, NaN) - Control of value limits

                                        - True: p_mw, q_mvar and vm_pu limits are enforced for the \
                                             ext_grid in OPF. The voltage limits set in the \
                                             ext_grid bus are enforced.

                                        - False: p_mw and vm_pu set points are enforced and *limits are\
                                              ignored*. The vm_pu set point is enforced and limits \
                                              of the bus table are ignored. Defaults to False if \
                                              "controllable" column exists in DataFrame

        \\* considered in load flow if calculate_voltage_angles = True

    EXAMPLE:
        create_ext_grid(net, 1, voltage=1.03)

        For three phase load flow

        create_ext_grid(net, 1, voltage=1.03, s_sc_max_mva=1000, rx_max=0.1, r0x0_max=0.1,\
                       x0x_max=1.0)
    """
```

## create_line

```python
def create_line(
    net: pandapowerNet,
    from_bus: Int,
    to_bus: Int,
    length_km: float,
    std_type: str,
    name: Optional[str] = None,
    index: Optional[Int] = None,
    geodata: Optional[Iterable[tuple[float, float]]]= None,
    df: float = 1.,
    parallel: int = 1,
    in_service: bool = True,
    max_loading_percent: float = nan,
    alpha: float = nan,
    temperature_degree_celsius: float = nan,
    **kwargs
) -> Int:
    """
    Creates a line element in net["line"]
    The line parameters are defined through the standard type library.


    INPUT:
        **net** - The net within this line should be created

        **from_bus** (int) - ID of the bus on one side which the line will be connected with

        **to_bus** (int) - ID of the bus on the other side which the line will be connected with

        **length_km** (float) - The line length in km

        **std_type** (string) - Name of a standard line type:

                                - Pre-defined in standard_linetypes

                                **or**

                                - Customized std_type made using **create_std_type()**

    OPTIONAL:
        **name** (string, None) - A custom name for this line

        **index** (int, None) - Force a specified ID if it is available. If None, the index one \
            higher than the highest already existing index is selected.

        **geodata**
        (Iterable[Tuple[int, int]|Tuple[float, float]], default None) -
        The geodata of the line. The first element should be the coordinates
        of from_bus and the last should be the coordinates of to_bus. The points
        in the middle represent the bending points of the line

        **in_service** (boolean, True) - True for in_service or False for out of service

        **df** (float, 1) - derating factor: maximum current of line in relation to nominal current\
            of line (from 0 to 1)

        **parallel** (integer, 1) - number of parallel line systems

        **max_loading_percent (float)** - maximum current loading (only needed for OPF)

        **alpha (float)** - temperature coefficient of resistance: R(T) = R(T_0) * (1 + alpha * (T - T_0))

        **temperature_degree_celsius (float)** - line temperature for which line resistance is adjusted

        **tdpf (bool)** - whether the line is considered in the TDPF calculation

        **wind_speed_m_per_s (float)** - wind speed at the line in m/s (TDPF)

        **wind_angle_degree (float)** - angle of attack between the wind direction and the line (TDPF)

        **conductor_outer_diameter_m (float)** - outer diameter of the line conductor in m (TDPF)

        **air_temperature_degree_celsius (float)** - ambient temperature in °C (TDPF)

        **reference_temperature_degree_celsius (float)** - reference temperature in °C for which \
            r_ohm_per_km for the line is specified (TDPF)

        **solar_radiation_w_per_sq_m (float)** - solar radiation on horizontal plane in W/m² (TDPF)

        **solar_absorptivity (float)** - Albedo factor for absorptivity of the lines (TDPF)

        **emissivity (float)** - Albedo factor for emissivity of the lines (TDPF)

        **r_theta_kelvin_per_mw (float)** - thermal resistance of the line (TDPF, only for \
            simplified method)

        **mc_joule_per_m_k (float)** - specific mass of the conductor multiplied by the specific \
            thermal capacity of the material (TDPF, only for thermal inertia consideration with \
                tdpf_delay_s parameter)

    OUTPUT:
        **index** (int) - The unique ID of the created line

    EXAMPLE:
        create_line(net, from_bus=0, to_bus=1, length_km=0.1,  std_type="NAYY 4x50 SE", name="line1")

    """
```

## create_lines

```python

def create_lines(
    net: pandapowerNet,
    from_buses: Sequence,
    to_buses: Sequence,
    length_km: float | Iterable[float],
    std_type: str,
    name: Optional[Iterable[str]] = None,
    index: Optional[Int] | Iterable[Int] = None,
    geodata: Optional[Iterable[Iterable[tuple[float, float]]]] = None,
    df: float | Iterable[float] = 1.,
    parallel: int | Iterable[int] = 1,
    in_service: bool | Iterable[bool] = True,
    max_loading_percent: float | Iterable[float] = nan,
    **kwargs
) -> npt.NDArray[Int]:
    """ Convenience function for creating many lines at once. Parameters 'from_buses' and 'to_buses'
        must be arrays of equal length. Other parameters may be either arrays of the same length or
        single or values. In any case the line parameters are defined through a single standard
        type, so all lines have the same standard type.


        INPUT:
            **net** - The net within this line should be created

            **from_buses** (list of int) - ID of the bus on one side which the line will be \
                connected with

            **to_buses** (list of int) - ID of the bus on the other side which the line will be \
                connected with

            **length_km** (list of float) - The line length in km

            **std_type** (string) - The line type of the lines.

        OPTIONAL:
            **name** (list of string, None) - A custom name for this line

            **index** (list of int, None) - Force a specified ID if it is available. If None, the\
                index one higher than the highest already existing index is selected.

            **geodata**
            (Iterable[Iterable[Tuple[x, y]]] or Iterable[Tuple[x, y]], default None) -
            The geodata of the line. The first element should be the coordinates
            of from_bus and the last should be the coordinates of to_bus. The points
            in the middle represent the bending points of the line

            **in_service** (list of boolean, True) - True for in_service or False for out of service

            **df** (list of float, 1) - derating factor: maximum current of line in relation to \
                nominal current of line (from 0 to 1)

            **parallel** (list of integer, 1) - number of parallel line systems

            **max_loading_percent (list of float)** - maximum current loading (only needed for OPF)

            **alpha (float)** - temperature coefficient of resistance: R(T) = R(T_0) * (1 + alpha * (T - T_0))

            **temperature_degree_celsius (float)** - line temperature for which line resistance is adjusted

            **tdpf (bool)** - whether the line is considered in the TDPF calculation

            **wind_speed_m_per_s (float)** - wind speed at the line in m/s (TDPF)

            **wind_angle_degree (float)** - angle of attack between the wind direction and the line (TDPF)

            **conductor_outer_diameter_m (float)** - outer diameter of the line conductor in m (TDPF)

            **air_temperature_degree_celsius (float)** - ambient temperature in °C (TDPF)

            **reference_temperature_degree_celsius (float)** - reference temperature in °C for \
                which r_ohm_per_km for the line is specified (TDPF)

            **solar_radiation_w_per_sq_m (float)** - solar radiation on horizontal plane in W/m² (TDPF)

            **solar_absorptivity (float)** - Albedo factor for absorptivity of the lines (TDPF)

            **emissivity (float)** - Albedo factor for emissivity of the lines (TDPF)

            **r_theta_kelvin_per_mw (float)** - thermal resistance of the line (TDPF, only for \
                simplified method)

            **mc_joule_per_m_k (float)** - specific mass of the conductor multiplied by the \
                specific thermal capacity of the material (TDPF, only for thermal inertia \
                consideration with tdpf_delay_s parameter)

        OUTPUT:
            **index** (list of int) - The unique ID of the created lines

        EXAMPLE:
            create_lines(net, from_buses=[0,1], to_buses=[2,3], length_km=0.1, std_type="NAYY 4x50 SE",
                         name=["line1", "line2"])

    """
```

## create_line_from_parameters

```python
def create_line_from_parameters(
    net: pandapowerNet,
    from_bus: Int,
    to_bus: Int,
    length_km: float,
    r_ohm_per_km: float,
    x_ohm_per_km: float,
    c_nf_per_km: float,
    max_i_ka: float,
    name: Optional[str] = None,
    index: Optional[Int] = None,
    type: Optional[LineType] = None,
    geodata: Optional[Iterable[tuple[float, float]]] = None,
    in_service: bool = True,
    df: float = 1.,
    parallel: int = 1,
    g_us_per_km: float = 0.,
    max_loading_percent: float = nan,
    alpha: float = nan,
    temperature_degree_celsius: float = nan,
    r0_ohm_per_km: float = nan,
    x0_ohm_per_km: float = nan,
    c0_nf_per_km: float = nan,
    g0_us_per_km: float = 0,
    endtemp_degree: float = nan, **kwargs
) -> Int:
    """
    Creates a line element in net["line"] from line parameters.

    INPUT:
        **net** - The net within this line should be created

        **from_bus** (int) - ID of the bus on one side which the line will be connected with

        **to_bus** (int) - ID of the bus on the other side which the line will be connected with

        **length_km** (float) - The line length in km

        **r_ohm_per_km** (float) - line resistance in ohm per km

        **x_ohm_per_km** (float) - line reactance in ohm per km

        **c_nf_per_km** (float) - line capacitance (line-to-earth) in nano Farad per km

        **r0_ohm_per_km** (float) - zero sequence line resistance in ohm per km

        **x0_ohm_per_km** (float) - zero sequence line reactance in ohm per km

        **c0_nf_per_km** (float) - zero sequence line capacitance in nano Farad per km

        **max_i_ka** (float) - maximum thermal current in kilo Ampere

    OPTIONAL:
        **name** (string, None) - A custom name for this line

        **index** (int, None) - Force a specified ID if it is available. If None, the index one \
            higher than the highest already existing index is selected.

        **in_service** (boolean, True) - True for in_service or False for out of service

        **type** (str, None) - type of line ("ol" for overhead line or "cs" for cable system)

        **df** (float, 1) - derating factor: maximum current of line in relation to nominal current\
            of line (from 0 to 1)

        **g_us_per_km** (float, 0) - dielectric conductance in micro Siemens per km

        **g0_us_per_km** (float, 0) - zero sequence dielectric conductance in micro Siemens per km

        **parallel** (integer, 1) - number of parallel line systems

        **geodata**
        (array, default None, shape= (,2)) -
        The geodata of the line. The first row should be the coordinates
        of bus a and the last should be the coordinates of bus b. The points
        in the middle represent the bending points of the line

        **max_loading_percent (float)** - maximum current loading (only needed for OPF)

        **alpha (float)** - temperature coefficient of resistance: R(T) = R(T_0) * (1 + alpha * (T - T_0)))

        **temperature_degree_celsius (float)** - line temperature for which line resistance is adjusted

        **tdpf (bool)** - whether the line is considered in the TDPF calculation

        **wind_speed_m_per_s (float)** - wind speed at the line in m/s (TDPF)

        **wind_angle_degree (float)** - angle of attack between the wind direction and the line (TDPF)

        **conductor_outer_diameter_m (float)** - outer diameter of the line conductor in m (TDPF)

        **air_temperature_degree_celsius (float)** - ambient temperature in °C (TDPF)

        **reference_temperature_degree_celsius (float)** - reference temperature in °C for which \
            r_ohm_per_km for the line is specified (TDPF)

        **solar_radiation_w_per_sq_m (float)** - solar radiation on horizontal plane in W/m² (TDPF)

        **solar_absorptivity (float)** - Albedo factor for absorptivity of the lines (TDPF)

        **emissivity (float)** - Albedo factor for emissivity of the lines (TDPF)

        **r_theta_kelvin_per_mw (float)** - thermal resistance of the line (TDPF, only for \
            simplified method)

        **mc_joule_per_m_k (float)** - specific mass of the conductor multiplied by the specific \
            thermal capacity of the material (TDPF, only for thermal inertia consideration with \
            tdpf_delay_s parameter)

    OUTPUT:
        **index** (int) - The unique ID of the created line

    EXAMPLE:
        create_line_from_parameters(net, from_bus=0, to_bus=1, length_km=0.1,
        r_ohm_per_km=.01, x_ohm_per_km=0.05, c_nf_per_km=10,
        max_i_ka=0.4, name="line1")

    """
```


## create_lines_from_parameters

```python
def create_lines_from_parameters(
    net: pandapowerNet,
    from_buses: Sequence,
    to_buses: Sequence,
    length_km: float | Iterable[float],
    r_ohm_per_km: float | Iterable[float],
    x_ohm_per_km: float | Iterable[float],
    c_nf_per_km: float | Iterable[float],
    max_i_ka: float | Iterable[float],
    name: Optional[Iterable[str]] = None,
    index: Optional[Int] | Iterable[Int] = None,
    type: Optional[LineType | Iterable[str]] = None,
    geodata: Optional[Iterable[Iterable[tuple[float, float]]]] = None,
    in_service: bool | Iterable[bool] = True,
    df: float | Iterable[float] = 1.,
    parallel: int | Iterable[int] = 1,
    g_us_per_km: float | Iterable[float] = 0.,
    max_loading_percent: float | Iterable[float] =nan,
    alpha: float = nan,
    temperature_degree_celsius: float = nan,
    r0_ohm_per_km: float | Iterable[float] = nan,
    x0_ohm_per_km: float | Iterable[float] = nan,
    c0_nf_per_km: float | Iterable[float] = nan,
    g0_us_per_km: float | Iterable[float] = nan,
    **kwargs
) -> npt.NDArray[Int]:
    """
    Convenience function for creating many lines at once. Parameters 'from_buses' and 'to_buses'
        must be arrays of equal length. Other parameters may be either arrays of the same length or
        single or values.

    INPUT:
        **net** - The net within this line should be created

        **from_buses** (list of int) - ID of the buses on one side which the lines will be connected with

        **to_buses** (list of int) - ID of the buses on the other side which the lines will be connected\
            with

        **length_km** (list of float) - The line length in km

        **r_ohm_per_km** (list of float) - line resistance in ohm per km

        **x_ohm_per_km** (list of float) - line reactance in ohm per km

        **c_nf_per_km** (list of float) - line capacitance in nano Farad per km

        **r0_ohm_per_km** (list of float) - zero sequence line resistance in ohm per km

        **x0_ohm_per_km** (list of float) - zero sequence line reactance in ohm per km

        **c0_nf_per_km** (list of float) - zero sequence line capacitance in nano Farad per km

        **max_i_ka** (list of float) - maximum thermal current in kilo Ampere

    OPTIONAL:
        **name** (list of string, None) - A custom name for this line

        **index** (list of int, None) - Force a specified ID if it is available. If None, the\
            index one higher than the highest already existing index is selected.

        **in_service** (list of boolean, True) - True for in_service or False for out of service

        **type** (list of string, None) - type of line ("ol" for overhead line or "cs" for cable system)

        **df** (list of float, 1) - derating factor: maximum current of line in relation to nominal current\
            of line (from 0 to 1)

        **g_us_per_km** (list of float, 0) - dielectric conductance in micro Siemens per km

        **g0_us_per_km** (list of float, 0) - zero sequence dielectric conductance in micro Siemens per km

        **parallel** (list of integer, 1) - number of parallel line systems

        **geodata**
        (array, default None, shape= (,2)) -
        The geodata of the line. The first row should be the coordinates
        of bus a and the last should be the coordinates of bus b. The points
        in the middle represent the bending points of the line

        **max_loading_percent (list of float)** - maximum current loading (only needed for OPF)

        **alpha (float)** - temperature coefficient of resistance: R(T) = R(T_0) * (1 + alpha * (T - T_0)))

        **temperature_degree_celsius (float)** - line temperature for which line resistance is adjusted

        **tdpf (bool)** - whether the line is considered in the TDPF calculation

        **wind_speed_m_per_s (float)** - wind speed at the line in m/s (TDPF)

        **wind_angle_degree (float)** - angle of attack between the wind direction and the line (TDPF)

        **conductor_outer_diameter_m (float)** - outer diameter of the line conductor in m (TDPF)

        **air_temperature_degree_celsius (float)** - ambient temperature in °C (TDPF)

        **reference_temperature_degree_celsius (float)** - reference temperature in °C for which \
            r_ohm_per_km for the line is specified (TDPF)

        **solar_radiation_w_per_sq_m (float)** - solar radiation on horizontal plane in W/m² (TDPF)

        **solar_absorptivity (float)** - Albedo factor for absorptivity of the lines (TDPF)

        **emissivity (float)** - Albedo factor for emissivity of the lines (TDPF)

        **r_theta_kelvin_per_mw (float)** - thermal resistance of the line (TDPF, only for \
            simplified method)

        **mc_joule_per_m_k (float)** - specific mass of the conductor multiplied by the specific \
            thermal capacity of the material (TDPF, only for thermal inertia consideration with \
            tdpf_delay_s parameter)

    OUTPUT:
        **index** (list of int) - The unique ID of the created lines

    EXAMPLE:
        create_lines_from_parameters(net, from_buses=[0,1], to_buses=[2,3], length_km=0.1,
        r_ohm_per_km=.01, x_ohm_per_km=0.05, c_nf_per_km=10, max_i_ka=0.4, name=["line1","line2"])

    """
```

## create_transformer

```python
def create_transformer(
    net: pandapowerNet,
    hv_bus: Int,
    lv_bus: Int,
    std_type: str,
    name: Optional[str] = None,
    tap_pos: int | float = nan,
    in_service: bool = True,
    index: Optional[Int] = None,
    max_loading_percent: float = nan,
    parallel: int = 1,
    df: float = 1.,
    tap_changer_type: Optional[str] = None,
    tap_dependency_table: bool = False,
    id_characteristic_table: Optional[int] = None,
    pt_percent: float = nan,
    oltc: bool = False,
    xn_ohm: float = nan,
    tap2_pos: int | float = nan,
    **kwargs
) -> Int:
    """
    Creates a two-winding transformer in table net.trafo.
    The trafo parameters are defined through the standard type library.

    INPUT:
        **net** (pandapowerNet) - the net within this transformer should be created

        **hv_bus** (int) - the bus on the high-voltage side on which the transformer will be connected to

        **lv_bus** (int) - τhe bus on the low-voltage side on which the transformer will be connected to

        **std_type** (str) - τhe used standard type from the standard type library

    **Zero sequence parameters** (added through std_type for three-phase load flow):

        **vk0_percent** (float) - zero sequence relative short-circuit voltage

        **vkr0_percent** (float) - real part of zero sequence relative short-circuit voltage

        **mag0_percent** (float) - ratio between magnetizing and short circuit impedance (zero sequence)

                                   z_mag0 / z0

        **mag0_rx** (float) - zero sequence magnetizing r/x ratio

        **si0_hv_partial** (float) - zero sequence short circuit impedance distribution in hv side

    OPTIONAL:
        **name** (str, None) - a custom name for this transformer

        **tap_pos** (int, nan) - current tap position of the transformer. Defaults to the medium position (tap_neutral)

        **in_service** (boolean, True) - True for in_service or False for out of service

        **index** (int, None) - force a specified ID if it is available. If None, the index one higher than the \
                                highest already existing index is selected

        **max_loading_percent** (float) - maximum current loading (only needed for OPF)

        **parallel** (int) - number of parallel transformers

        **df** (float) - derating factor: maximum current of transformer in relation to nominal current of transformer \
                         (from 0 to 1)

        **tap_dependency_table** (boolean, False) - True if transformer parameters (voltage ratio, angle, impedance) \
            must be adjusted dependent on the tap position of the transformer. Requires the additional column \
            "id_characteristic_table". The function pandapower.control.trafo_characteristic_table_diagnostic \
            can be used for sanity checks. \
            The function pandapower.control.create_trafo_characteristic_object can be used to create \
            SplineCharacteristic objects in the net.trafo_characteristic_spline table and add the additional column \
            "id_characteristic_spline" to set up the reference to the spline characteristics.

        **id_characteristic_table** (int, None) - references the index of the characteristic from the lookup table \
                                                 net.trafo_characteristic_table

        **tap_changer_type** (str, None) - specifies the phase shifter type ("Ratio", "Symmetrical", "Ideal", \
                                           "Tabular", None: no tap changer)

        **xn_ohm** (float) - impedance of the grounding reactor (Z_N) for short circuit calculation

        **tap2_pos** (int, float, nan) - current tap position of the second tap changer of the transformer. \
                                         Defaults to the medium position (tap2_neutral)

    OUTPUT:
        **index** (int) - the unique ID of the created transformer

    EXAMPLE:
        create_transformer(net, hv_bus=0, lv_bus=1, std_type="0.4 MVA 10/0.4 kV", name="trafo1")
    """
```

## create_transformer_from_parameters

```python
def create_transformer_from_parameters(
    net: pandapowerNet,
    hv_bus: Int,
    lv_bus: Int,
    sn_mva: float,
    vn_hv_kv: float,
    vn_lv_kv: float,
    vkr_percent: float,
    vk_percent: float,
    pfe_kw: float,
    i0_percent: float,
    shift_degree: float = 0,
    tap_side: Optional[HVLVType] = None,
    tap_neutral: int | float = nan,
    tap_max: int | float = nan,
    tap_min: int | float = nan,
    tap_step_percent: float = nan,
    tap_step_degree: float = nan,
    tap_pos: int | float = nan,
    tap_changer_type: Optional[TapChangerWithTabularType] = None,
    id_characteristic_table: Optional[int] = None,
    in_service: bool = True,
    name: Optional[str] = None,
    vector_group: Optional[str] = None,
    index: Optional[Int] = None,
    max_loading_percent: float = nan,
    parallel: int = 1,
    df: float = 1.,
    vk0_percent: float = nan,
    vkr0_percent: float = nan,
    mag0_percent: float = nan,
    mag0_rx: float = nan,
    si0_hv_partial: float = nan,
    pt_percent: float = nan,
    oltc: bool = False,
    tap_dependency_table: bool = False,
    xn_ohm: float = nan,
    tap2_side: Optional[HVLVType] = None,
    tap2_neutral: int | float = nan,
    tap2_max: int | float = nan,
    tap2_min: int | float = nan,
    tap2_step_percent: float = nan,
    tap2_step_degree: float = nan,
    tap2_pos: int | float = nan,
    tap2_changer_type: Optional[TapChangerType] = None,
    **kwargs
) -> Int:
    """
    Creates a two-winding transformer in table net.trafo with the specified parameters.

    INPUT:
        **net** (pandapowerNet) - the net within this transformer should be created

        **hv_bus** (int) - the bus on the high-voltage side on which the transformer will be connected to

        **lv_bus** (int) - the bus on the low-voltage side on which the transformer will be connected to

        **sn_mva** (float) - rated apparent power

        **vn_hv_kv** (float) - rated voltage on high voltage side

        **vn_lv_kv** (float) - rated voltage on low voltage side

        **vkr_percent** (float) - real part of relative short-circuit voltage

        **vk_percent** (float) - relative short-circuit voltage

        **pfe_kw** (float)  - iron losses in kW

        **i0_percent** (float) - open loop losses in percent of rated current

        **vector_group** (str) - vector group of the transformer

                                    HV side is Uppercase letters and LV side is lower case

        **vk0_percent** (float) - zero sequence relative short-circuit voltage

        **vkr0_percent** (float) - real part of zero sequence relative short-circuit voltage

        **mag0_percent** (float) - zero sequence magnetizing impedance/ vk0

        **mag0_rx** (float) - zero sequence magnetizing R/X ratio

        **si0_hv_partial** (float) - Distribution of zero sequence leakage impedances for HV side

    OPTIONAL:

        **in_service** (boolean) - True for in_service or False for out of service

        **parallel** (int) - number of parallel transformers

        **name** (str) - A custom name for this transformer

        **shift_degree** (float) - angle shift over the transformer*

        **tap_side** (str) - position of tap changer ("hv", "lv")

        **tap_pos** (int, nan) - current tap position of the transformer. Defaults to the medium position (tap_neutral)

        **tap_neutral** (int, nan) - tap position where the transformer ratio is equal to the ratio of the \
                                     rated voltages

        **tap_max** (int, nan) - maximum allowed tap position

        **tap_min** (int, nan) - minimum allowed tap position

        **tap_step_percent** (float) - tap step size for voltage magnitude in percent

        **tap_step_degree** (float) - tap step size for voltage angle in degree*

        **tap_changer_type** (str, None) - specifies the phase shifter type ("Ratio", "Symmetrical", "Ideal", \
                                           "Tabular", None: no tap changer)*

        **index** (int, None) - force a specified ID if it is available. If None, the index one higher than the \
                                highest already existing index is selected.

        **max_loading_percent** (float) - maximum current loading (only needed for OPF)

        **df** (float) - derating factor: maximum current of transformer in relation to nominal \
                                          current of transformer (from 0 to 1)

        **tap_dependency_table** (boolean, False) - True if transformer parameters (voltage ratio, angle, impedance) \
            must be adjusted dependent on the tap position of the transformer. Requires the additional column \
            "id_characteristic_table". The function pandapower.control.trafo_characteristic_table_diagnostic \
            can be used for sanity checks. \
            The function pandapower.control.create_trafo_characteristic_object can be used to create \
            SplineCharacteristic objects in the net.trafo_characteristic_spline table and add the additional column \
            "id_characteristic_spline" to set up the reference to the spline characteristics.

        **id_characteristic_table** (int, None) - references the index of the characteristic from the lookup table \
                                                 net.trafo_characteristic_table

        **pt_percent** (float, nan) - (short circuit only)

        **oltc** (boolean, False) - (short circuit only)

        **xn_ohm** (float) - impedance of the grounding reactor (Z_N) for short circuit calculation

        **tap2_side** (str) - position of the second tap changer ("hv", "lv")

        **tap2_pos** (int, nan) - current tap position of the second tap changer of the transformer. \
                                  Defaults to the medium position (tap2_neutral)

        **tap2_neutral** (int, nan) - second tap position where the transformer ratio is equal to the \
                                      ratio of the rated voltages

        **tap2_max** (int, nan) - maximum allowed tap position of the second tap changer

        **tap2_min** (int, nan) - minimum allowed tap position of the second tap changer

        **tap2_step_percent** (float, nan) - second tap step size for voltage magnitude in percent

        **tap2_step_degree** (float, nan) - second tap step size for voltage angle in degree*

        **tap2_changer_type** (str, None) - specifies the tap changer type ("Ratio", "Symmetrical", "Ideal", \
                                            None: no tap changer)*

        **leakage_resistance_ratio_hv** (bool) - ratio of transformer short-circuit resistance on HV side (default 0.5)

        **leakage_reactance_ratio_hv** (bool) - ratio of transformer short-circuit reactance on HV side (default 0.5)

        \\* only considered in load flow if calculate_voltage_angles = True

    OUTPUT:
        **index** (int) - the unique ID of the created transformer

    EXAMPLE:
        create_transformer_from_parameters(net, hv_bus=0, lv_bus=1, name="trafo1", sn_mva=40, vn_hv_kv=110, \
                                           vn_lv_kv=10, vk_percent=10, vkr_percent=0.3, pfe_kw=30, i0_percent=0.1, \
                                           shift_degree=30)
    """
```

## create_transformers_from_parameters

```python
def create_transformers_from_parameters( # index missing ?
    net: pandapowerNet,
    hv_buses: Sequence,
    lv_buses: Sequence,
    sn_mva: float | Iterable[float],
    vn_hv_kv: float | Iterable[float],
    vn_lv_kv: float | Iterable[float],
    vkr_percent: float | Iterable[float],
    vk_percent: float | Iterable[float],
    pfe_kw: float | Iterable[float],
    i0_percent: float | Iterable[float],
    shift_degree: float | Iterable[float] = 0,
    tap_side: Optional[HVLVType | Iterable[str]] = None,
    tap_neutral: int | Iterable[int] | float = nan,
    tap_max: int | Iterable[int] | float = nan,
    tap_min: int | Iterable[int] | float = nan,
    tap_step_percent: float | Iterable[float] = nan,
    tap_step_degree: float | Iterable[float] = nan,
    tap_pos: int | Iterable[int] | float = nan,
    tap_changer_type: Optional[TapChangerWithTabularType | Iterable[str]] = None,
    id_characteristic_table: Optional[int] | Iterable[Optional[int]] = None,
    in_service: bool | Iterable[bool] = True,
    name: Optional[Iterable[str]] = None,
    vector_group: Optional[str | Iterable[str]] = None,
    index: Optional[Int] | Iterable[Int] = None,
    max_loading_percent: float | Iterable[float] = nan,
    parallel: int | Iterable[int] = 1,
    df: float | Iterable[float] = 1.,
    vk0_percent: float | Iterable[float] = nan,
    vkr0_percent: float | Iterable[float] = nan,
    mag0_percent: float | Iterable[float] = nan,
    mag0_rx: float | Iterable[float] = nan,
    si0_hv_partial: float | Iterable[float] = nan,
    pt_percent: float | Iterable[float] = nan,
    oltc: bool | Iterable[bool] = False,
    tap_dependency_table: bool | Iterable[bool] = False,
    xn_ohm: float | Iterable[float] = nan,
    tap2_side: Optional[HVLVType | Iterable[str]] = None,
    tap2_neutral: int | Iterable[int] | float = nan,
    tap2_max: int | Iterable[int] | float = nan,
    tap2_min: int | Iterable[int] | float = nan,
    tap2_step_percent: float | Iterable[float] = nan,
    tap2_step_degree: float | Iterable[float] = nan,
    tap2_pos: int | Iterable[int] | float = nan,
    tap2_changer_type: Optional[TapChangerType | Iterable[str]] = None,
    **kwargs
) -> npt.NDArray[Int]:
    """
    Creates several two-winding transformers in table net.trafo with the specified parameters.

    INPUT:
        **net** (pandapowerNet) - the net within this transformer should be created

        **hv_bus** (list of int) - the bus on the high-voltage side on which the transformer will be connected to

        **lv_bus** (list of int) - the bus on the low-voltage side on which the transformer will be connected to

        **sn_mva** (list of float) - rated apparent power

        **vn_hv_kv** (list of float) - rated voltage on high voltage side

        **vn_lv_kv** (list of float) - rated voltage on low voltage side

        **vkr_percent** (list of float) - real part of relative short-circuit voltage

        **vk_percent** (list of float) - relative short-circuit voltage

        **pfe_kw** (list of float)  - iron losses in kW

        **i0_percent** (list of float) - open loop losses in percent of rated current

        **vector_group** (list of str) - Vector group of the transformer

            HV side is Uppercase letters and LV side is lower case

        **vk0_percent** (list of float) - zero sequence relative short-circuit voltage

        **vkr0_percent** (list of float) - real part of zero sequence relative short-circuit voltage

        **mag0_percent** (list of float) - zero sequence magnetizing impedance/ vk0

        **mag0_rx** (list of float) - zero sequence magnetizing R/X ratio

        **si0_hv_partial** (list of float) - distribution of zero sequence leakage impedances for HV side

    OPTIONAL:

        **in_service** (list of boolean) - True for in_service or False for out of service

        **parallel** (list of int) - number of parallel transformers

        **name** (list of str) - a custom name for this transformer

        **shift_degree** (list of float) - angle shift over the transformer*

        **tap_side** (list of str) - position of tap changer ("hv", "lv")

        **tap_pos** (list of int, nan) - current tap position of the transformer. Defaults to the neutral \
                                         tap position (tap_neutral)

        **tap_neutral** (list of int, nan) - tap position where the transformer ratio is equal to the ratio \
                                             of the rated voltages

        **tap_max** (list of int, nan) - maximum allowed tap position

        **tap_min** (list of int, nan) - minimum allowed tap position

        **tap_step_percent** (list of float) - tap step size for voltage magnitude in percent

        **tap_step_degree** (list of float) - tap step size for voltage angle in degree*

        **tap_changer_type** (list of str, None) - specifies the tap changer type ("Ratio", "Symmetrical", "Ideal", \
                                                   "Tabular", None: no tap changer)*

        **index** (list of int, None) - force a specified ID if it is available. If None, the index one \
                                        higher than the highest already existing index is selected.

        **max_loading_percent (list of float)** - maximum current loading (only needed for OPF)

        **df** (list of float) - derating factor: maximum current of transformer in relation to nominal \
                                                  current of transformer (from 0 to 1)

        **tap_dependency_table** (list of boolean, False) - True if transformer parameters (voltage ratio, angle, \
            impedance) must be adjusted dependent on the tap position of the transformer. Requires the additional \
            column "id_characteristic_table". The function pandapower.control.trafo_characteristic_table_diagnostic \
            can be used for sanity checks. \
            The function pandapower.control.create_trafo_characteristic_object can be used to create \
            SplineCharacteristic objects in the net.trafo_characteristic_spline table and add the additional column \
            "id_characteristic_spline" to set up the reference to the spline characteristics.

        **id_characteristic_table** (list of int, None) - references the index of the characteristic from the lookup \
            table net.trafo_characteristic_table

        **pt_percent** (list of float, nan) - (short circuit only)

        **oltc** (list of bool, False) - (short circuit only)

        **xn_ohm** (list of float) - impedance of the grounding reactor (Z_N) for short circuit calculation

        **tap2_side** (list of str) - position of the second tap changer ("hv", "lv")

        **tap2_pos** (list of int, nan) - current tap position of the second tap changer of the transformer. \
                                          Defaults to the medium position (tap2_neutral)

        **tap2_neutral** (list of int, nan) - second tap position where the transformer ratio is equal to the \
                                              ratio of the rated voltages

        **tap2_max** (list of int, nan) - maximum allowed tap position of the second tap changer

        **tap2_min** (list of int, nan) - minimum allowed tap position of the second tap changer

        **tap2_step_percent** (list of float) - second tap step size for voltage magnitude in percent

        **tap2_step_degree** (list of float) - second tap step size for voltage angle in degree*

        **tap2_changer_type** (list of str, None) - specifies the tap changer type ("Ratio", "Symmetrical", "Ideal", \
                                                    None: no tap changer)*

        \\* only considered in load flow if calculate_voltage_angles = True

    OUTPUT:
        **index** (list of int) - The list of IDs of the created transformers

    EXAMPLE:
        create_transformers_from_parameters(net, hv_bus=[0, 1], lv_bus=[2, 3], name="trafo1", sn_mva=40, \
                                            vn_hv_kv=110, vn_lv_kv=10, vk_percent=10, vkr_percent=0.3, pfe_kw=30, \
                                            i0_percent=0.1, shift_degree=30)
    """
```

## create_transformer3w

```python
def create_transformer3w(
    net: pandapowerNet,
    hv_bus: Int,
    mv_bus: Int,
    lv_bus: Int,
    std_type: str,
    name: Optional[str] = None,
    tap_pos: int | float = nan,
    in_service: bool = True,
    index: Optional[Int] = None,
    max_loading_percent: float = nan,
    tap_changer_type: Optional[TapChangerWithTabularType] = None,
    tap_at_star_point: bool = False,
    tap_dependency_table: bool = False,
    id_characteristic_table: Optional[int] = None,
    **kwargs
) -> Int:
    """
    Creates a three-winding transformer in table net.trafo3w.
    The trafo parameters are defined through the standard type library.

    INPUT:
        **net** (pandapowerNet) - the net within this transformer should be created

        **hv_bus** (int) - The bus on the high-voltage side on which the transformer will be connected to

        **mv_bus** (int) - The medium voltage bus on which the transformer will be connected to

        **lv_bus** (int) - The bus on the low-voltage side on which the transformer will be connected to

        **std_type** (str) - the used standard type from the standard type library

    OPTIONAL:
        **name** (str) - a custom name for this transformer

        **tap_pos** (int, nan) - current tap position of the transformer. Defaults to the medium position (tap_neutral)

        **tap_changer_type** (str, None) - specifies the tap changer type ("Ratio", "Symmetrical", "Ideal", "Tabular", \
                                           None: no tap changer)*

        **tap_at_star_point** (boolean) - whether tap changer is located at the star point of the 3w-transformer \
                                          or at the bus

        **in_service** (boolean) - True for in_service or False for out of service

        **index** (int, None) - force a specified ID if it is available. If None, the index one \
                                higher than the highest already existing index is selected.

        **max_loading_percent** (float) - maximum current loading (only needed for OPF)

        **tap_at_star_point** (bool) - whether tap changer is modelled at star point or at the bus

        **tap_dependency_table** (boolean, False) - True if transformer parameters (voltage ratio, angle, impedance) \
            must be adjusted dependent on the tap position of the transformer. Requires the additional column \
            "id_characteristic_table". The function pandapower.control.trafo_characteristic_table_diagnostic \
            can be used for sanity checks. \
            The function pandapower.control.create_trafo_characteristic_object can be used to create \
            SplineCharacteristic objects in the net.trafo_characteristic_spline table and add the additional column \
            "id_characteristic_spline" to set up the reference to the spline characteristics.

        **id_characteristic_table** (int, None) - references the index of the characteristic from the lookup table \
                                                 net.trafo_characteristic_table

    OUTPUT:
        **index** (int) - the unique ID of the created transformer

    EXAMPLE:
        create_transformer3w(net, hv_bus=0, mv_bus=1, lv_bus=2, name="trafo1", std_type="63/25/38 MVA 110/20/10 kV")
    """
```

## create_transformer3w_from_parameters

```python
def create_transformer3w_from_parameters(
        net: pandapowerNet,
        hv_bus: Int,
        mv_bus: Int,
        lv_bus: Int,
        vn_hv_kv: float,
        vn_mv_kv: float,
        vn_lv_kv: float,
        sn_hv_mva: float,
        sn_mv_mva: float,
        sn_lv_mva: float,
        vk_hv_percent: float,
        vk_mv_percent: float,
        vk_lv_percent: float,
        vkr_hv_percent: float,
        vkr_mv_percent: float,
        vkr_lv_percent: float,
        pfe_kw: float,
        i0_percent: float,
        shift_mv_degree: float = 0.,
        shift_lv_degree: float = 0.,
        tap_side: Optional[HVMVLVType] = None,
        tap_step_percent: float = nan,
        tap_step_degree: float = nan,
        tap_pos: int | float = nan,
        tap_neutral: int | float = nan,
        tap_max: int | float = nan,
        tap_changer_type: Optional[TapChangerWithTabularType] = None,
        tap_min: Optional[float] = nan,
        name: Optional[str] = None,
        in_service: bool = True,
        index: Optional[Int] = None,
        max_loading_percent: float = nan,
        tap_at_star_point: bool = False,
        vk0_hv_percent: float = nan,
        vk0_mv_percent: float = nan,
        vk0_lv_percent: float = nan,
        vkr0_hv_percent: float = nan,
        vkr0_mv_percent: float = nan,
        vkr0_lv_percent: float = nan,
        vector_group: Optional[str] = None,
        tap_dependency_table: bool = False,
        id_characteristic_table: Optional[int] = None,
        **kwargs) -> Int:
    """
    Adds a three-winding transformer in table net.trafo3w with the specified parameters.
    The model currently only supports one tap changer per 3w-transformer.

    Input:
        **net** (pandapowerNet) - the net within this transformer should be created

        **hv_bus** (int) - the bus on the high-voltage side on which the transformer will be connected to

        **mv_bus** (int) - The bus on the middle-voltage side on which the transformer will be connected to

        **lv_bus** (int) - The bus on the low-voltage side on which the transformer will be connected to

        **vn_hv_kv** (float) - rated voltage on high voltage side

        **vn_mv_kv** (float) - rated voltage on medium voltage side

        **vn_lv_kv** (float) - rated voltage on low voltage side

        **sn_hv_mva** (float) - rated apparent power on high voltage side

        **sn_mv_mva** (float) - rated apparent power on medium voltage side

        **sn_lv_mva** (float) - rated apparent power on low voltage side

        **vk_hv_percent** (float) - short circuit voltage from high to medium voltage

        **vk_mv_percent** (float) - short circuit voltage from medium to low voltage

        **vk_lv_percent** (float) - short circuit voltage from high to low voltage

        **vkr_hv_percent** (float) - real part of short circuit voltage from high to medium voltage

        **vkr_mv_percent** (float) - real part of short circuit voltage from medium to low voltage

        **vkr_lv_percent** (float) - real part of short circuit voltage from high to low voltage

        **pfe_kw** (float) - iron losses in kW

        **i0_percent** (float) - open loop losses

    OPTIONAL:
        **shift_mv_degree** (float, 0) - angle shift to medium voltage side*

        **shift_lv_degree** (float, 0) - angle shift to low voltage side*

        **tap_step_percent** (float) - tap step in percent

        **tap_step_degree** (float) - tap phase shift angle in degrees

        **tap_side** (str, None) - "hv", "mv", "lv"

        **tap_neutral** (int, nan) - default tap position

        **tap_min** (int, nan) - Minimum tap position

        **tap_max** (int, nan) - Maximum tap position

        **tap_pos** (int, nan) - current tap position of the transformer. Defaults to the medium position (tap_neutral)

        **tap_changer_type** (str, None) - specifies the tap changer type ("Ratio", "Symmetrical", "Ideal", "Tabular", \
                                           None: no tap changer)

        **tap_at_star_point** (boolean) - Whether tap changer is located at the star point of the 3w-transformer \
                                          or at the bus

        **name** (str, None) - name of the 3-winding transformer

        **in_service** (boolean, True) - True for in_service or False for out of service

        **max_loading_percent** (float) - maximum current loading (only needed for OPF)

        **tap_dependency_table** (boolean, False) - True if transformer parameters (voltage ratio, angle, impedance) \
            must be adjusted dependent on the tap position of the transformer. Requires the additional column \
            "id_characteristic_table". The function pandapower.control.trafo_characteristic_table_diagnostic \
            can be used for sanity checks. \
            The function pandapower.control.create_trafo_characteristic_object can be used to create \
            SplineCharacteristic objects in the net.trafo_characteristic_spline table and add the additional column \
            "id_characteristic_spline" to set up the reference to the spline characteristics.

        **id_characteristic_table** (int, None) - references the index of the characteristic from the lookup table \
                                                 net.trafo_characteristic_table

        **vk0_hv_percent** (float) - zero sequence short circuit voltage from high to medium voltage

        **vk0_mv_percent** (float) - zero sequence short circuit voltage from medium to low voltage

        **vk0_lv_percent** (float) - zero sequence short circuit voltage from high to low voltage

        **vkr0_hv_percent** (float) - zero sequence real part of short circuit voltage from high to medium voltage

        **vkr0_mv_percent** (float) - zero sequence real part of short circuit voltage from medium to low voltage

        **vkr0_lv_percent** (float) - zero sequence real part of short circuit voltage from high to low voltage

        **vector_group** (str) - vector group of the 3w-transformer

    OUTPUT:
        **trafo_id** - the unique trafo_id of the created 3w-transformer

    Example:
        create_transformer3w_from_parameters(net, hv_bus=0, mv_bus=1, lv_bus=2, name="trafo1", sn_hv_mva=40, \
                                             sn_mv_mva=20, sn_lv_mva=20, vn_hv_kv=110, vn_mv_kv=20, vn_lv_kv=10, \
                                             vk_hv_percent=10,vk_mv_percent=11, vk_lv_percent=12, vkr_hv_percent=0.3, \
                                             vkr_mv_percent=0.31, vkr_lv_percent=0.32, pfe_kw=30, i0_percent=0.1, \
                                             shift_mv_degree=30, shift_lv_degree=30)
    """
```

## create_transformers3w_from_parameters

```python
def create_transformers3w_from_parameters( # no index ?
        net: pandapowerNet,
        hv_buses: Sequence,
        mv_buses: Sequence,
        lv_buses: Sequence,
        vn_hv_kv: float | Iterable[float],
        vn_mv_kv: float | Iterable[float],
        vn_lv_kv: float | Iterable[float],
        sn_hv_mva: float | Iterable[float],
        sn_mv_mva: float | Iterable[float],
        sn_lv_mva: float | Iterable[float],
        vk_hv_percent: float | Iterable[float],
        vk_mv_percent: float | Iterable[float],
        vk_lv_percent: float | Iterable[float],
        vkr_hv_percent: float | Iterable[float],
        vkr_mv_percent: float | Iterable[float],
        vkr_lv_percent: float | Iterable[float],
        pfe_kw: float | Iterable[float],
        i0_percent: float | Iterable[float],
        shift_mv_degree: float | Iterable[float] = 0.,
        shift_lv_degree: float | Iterable[float] = 0.,
        tap_side: Optional[HVMVLVType | Iterable[str]] = None,
        tap_step_percent: float | Iterable[float] = nan,
        tap_step_degree: float | Iterable[float] = nan,
        tap_pos: int | Iterable[int] | float = nan,
        tap_neutral: int | Iterable[int] | float = nan,
        tap_max: int | Iterable[int] | float = nan,
        tap_min: int | Iterable[int] | float = nan,
        name: Optional[Iterable[str]] = None,
        in_service: bool | Iterable[bool] = True,
        index: Optional[Int] | Iterable[Int] = None,
        max_loading_percent: float | Iterable[float] = nan,
        tap_at_star_point: bool | Iterable[bool] = False,
        tap_changer_type: Optional[float | Iterable[float]] = None,
        vk0_hv_percent: float | Iterable[float] = nan,
        vk0_mv_percent: float | Iterable[float] = nan,
        vk0_lv_percent: float | Iterable[float] = nan,
        vkr0_hv_percent: float | Iterable[float] = nan,
        vkr0_mv_percent: float | Iterable[float] = nan,
        vkr0_lv_percent: float | Iterable[float] = nan,
        vector_group: Optional[str | Iterable[str]] = None,
        tap_dependency_table: bool | Iterable[bool] = False,
        id_characteristic_table: Optional[int] | Iterable[Optional[int]] = None,
        **kwargs) -> npt.NDArray[np.integer]:
    """
    Adds multiple three-winding transformers in table net.trafo3w with the specified parameters.
    The model currently only supports one tap changer per 3w-transformer.

    Input:
        **net** (pandapowerNet) - the net within this transformer should be created

        **hv_bus** (list of int) - The bus on the high-voltage side on which the transformer will be connected to

        **mv_bus** (list of int) - The bus on the middle-voltage side on which the transformer will be connected to

        **lv_bus** (list of int) - The bus on the low-voltage side on which the transformer will be connected to

        **vn_hv_kv** (list of float) - rated voltage on high voltage side

        **vn_mv_kv** (list of float) - rated voltage on medium voltage side

        **vn_lv_kv** (list of float) - rated voltage on low voltage side

        **sn_hv_mva** (list of float) - rated apparent power on high voltage side

        **sn_mv_mva** (list of float) - rated apparent power on medium voltage side

        **sn_lv_mva** (list of float) - rated apparent power on low voltage side

        **vk_hv_percent** (list of float) - short circuit voltage from high to medium voltage

        **vk_mv_percent** (list of float) - short circuit voltage from medium to low voltage

        **vk_lv_percent** (list of float) - short circuit voltage from high to low voltage

        **vkr_hv_percent** (list of float) - real part of short circuit voltage from high to medium voltage

        **vkr_mv_percent** (list of float) - real part of short circuit voltage from medium to low voltage

        **vkr_lv_percent** (list of float) - real part of short circuit voltage from high to low voltage

        **pfe_kw** (list of float) - iron losses in kW

        **i0_percent** (list of float) - open loop losses

    OPTIONAL:

        **shift_mv_degree** (list of float, 0) - angle shift to medium voltage side*

        **shift_lv_degree** (list of float, 0) - angle shift to low voltage side*

        **tap_step_percent** (list of float) - tap step in percent

        **tap_step_degree** (list of float) - tap phase shift angle in degrees*

        **tap_side** (list of string, None) - "hv", "mv", "lv"

        **tap_neutral** (list of int, nan) - default tap position

        **tap_min** (list of int, nan) - minimum tap position

        **tap_max** (list of int, nan) - maximum tap position

        **tap_pos** (list of int, nan) - current tap position of the transformer. Defaults to the medium position \
                                         (tap_neutral)

        **tap_changer_type** (list of str, None) - specifies the tap changer type ("Ratio", "Symmetrical", "Ideal", \
                                                   "Tabular", None: no tap changer)*

        **tap_at_star_point** (list of boolean) - whether tap changer is located at the star point of the \
                                                  3w-transformer or at the bus

        **name** (list of str, None) - name of the 3-winding transformer

        **in_service** (list of boolean, True) - True for in_service or False for out of service

        **max_loading_percent** (list of float) - maximum current loading (only needed for OPF)

        **tap_dependency_table** (list of boolean, False) - True if transformer parameters (voltage ratio, angle, \
            impedance) must be adjusted dependent on the tap position of the transformer. Requires the additional \
            column "id_characteristic_table". The function pandapower.control.trafo_characteristic_table_diagnostic \
            can be used for sanity checks. \
            The function pandapower.control.create_trafo_characteristic_object can be used to create \
            SplineCharacteristic objects in the net.trafo_characteristic_spline table and add the additional column \
            "id_characteristic_spline" to set up the reference to the spline characteristics.

        **id_characteristic_table** (list of int, nan) - references the index of the characteristic from the \
                                                         lookup table net.trafo_characteristic_table

        **vk0_hv_percent** (list of float) - zero sequence short circuit voltage from high to medium voltage

        **vk0_mv_percent** (list of float) - zero sequence short circuit voltage from medium to low voltage

        **vk0_lv_percent** (list of float) - zero sequence short circuit voltage from high to low voltage

        **vkr0_hv_percent** (list of float) - zero sequence real part of short circuit voltage from high to \
                                              medium voltage

        **vkr0_mv_percent** (list of float) - zero sequence real part of short circuit voltage from medium to \
                                              low voltage

        **vkr0_lv_percent** (list of float) - zero sequence real part of short circuit voltage from high to low voltage

        **vector_group** (list of str) - vector group of the 3w-transformers

        \\* only considered in load flow if calculate_voltage_angles = True

    OUTPUT:
        **trafo_id** (list of int) - list of trafo_ids of the created 3w-transformers

    Example:
        create_transformers3w_from_parameters(net, hv_bus=[0, 3], mv_bus=[1, 4], lv_bus=[2, 5], name="trafo1", \
                                              sn_hv_mva=40, sn_mv_mva=20, sn_lv_mva=20, vn_hv_kv=110, vn_mv_kv=20, \
                                              vn_lv_kv=10, vk_hv_percent=10,vk_mv_percent=11, vk_lv_percent=12, \
                                              vkr_hv_percent=0.3, vkr_mv_percent=0.31, vkr_lv_percent=0.32, pfe_kw=30, \
                                              i0_percent=0.1, shift_mv_degree=30, shift_lv_degree=30)
    """
```

## create_switch

```python
def create_switch(
    net: pandapowerNet,
    bus: Int,
    element: Int,
    et: SwitchElementType,
    closed: bool = True,
    type: Optional[SwitchType] = None,
    name: Optional[str] = None,
    index: Optional[Int] = None,
    z_ohm: float = 0,
    in_ka: float = nan,
    **kwargs
) -> Int:
    """
    Adds a switch in the net["switch"] table.

    Switches can be either between two buses (bus-bus switch) or at the end of a line or transformer
    element (bus-element switch).

    Two buses that are connected through a closed bus-bus switches are fused in the power flow if
    the switch is closed or separated if the switch is open.

    An element that is connected to a bus through a bus-element switch is connected to the bus
    if the switch is closed or disconnected if the switch is open.

    INPUT:
        **net** (pandapowerNet) - The net within which this switch should be created

        **bus** - The bus that the switch is connected to

        **element** - index of the element: bus id if et == "b", line id if et == "l", trafo id if \
            et == "t"

        **et** - (string) element type: "l" = switch between bus and line, "t" = switch between
            bus and transformer, "t3" = switch between bus and transformer3w, "b" = switch between
            two buses

    OPTIONAL:
        **closed** (boolean, True) - switch position: False = open, True = closed

        **type** (str, None) - indicates the type of switch: "LS" = Load Switch, "CB" = \
            Circuit Breaker, "LBS" = Load Break Switch or "DS" = Disconnecting Switch

        **z_ohm** (float, 0) - indicates the resistance of the switch, which has effect only on
            bus-bus switches, if sets to 0, the buses will be fused like before, if larger than
            0 a branch will be created for the switch which has also effects on the bus mapping

        **name** (string, default None) - The name for this switch

        **in_ka** (float, default None) - maximum current that the switch can carry
            normal operating conditions without tripping

    OUTPUT:
        **sid** - The unique switch_id of the created switch

    EXAMPLE:
        create_switch(net, bus=0, element=1, et='b', type="LS", z_ohm=0.1)

        create_switch(net, bus=0, element=1, et='l')

    """
```

## create_switches

```python
def create_switches(
    net: pandapowerNet,
    buses: Sequence,
    elements: Sequence,
    et: SwitchElementType | Sequence[str],
    closed: bool = True,
    type: Optional[SwitchType] = None,
    name: Optional[Iterable[str]] = None,
    index: Optional[Int] | Iterable[Int] = None,
    z_ohm: float = 0,
    in_ka: float = nan,
    **kwargs
) -> Int:
    """
    Adds a switch in the net["switch"] table.

    Switches can be either between two buses (bus-bus switch) or at the end of a line or transformer
    element (bus-element switch).

    Two buses that are connected through a closed bus-bus switches are fused in the power flow if
    the switch is closed or separated if the switch is open.

    An element that is connected to a bus through a bus-element switch is connected to the bus
    if the switch is closed or disconnected if the switch is open.

    INPUT:
        **net** (pandapowerNet) - The net within which this switch should be created

        **buses** (list)- The bus that the switch is connected to

        **element** (list)- index of the element: bus id if et == "b", line id if et == "l", \
            trafo id if et == "t"

        **et** - (list) element type: "l" = switch between bus and line, "t" = switch between
            bus and transformer, "t3" = switch between bus and transformer3w, "b" = switch between
            two buses

    OPTIONAL:
        **closed** (boolean, True) - switch position: False = open, True = closed

        **type** (str, None) - indicates the type of switch: "LS" = Load Switch, "CB" = \
            Circuit Breaker, "LBS" = Load Break Switch or "DS" = Disconnecting Switch

        **z_ohm** (float, 0) - indicates the resistance of the switch, which has effect only on
            bus-bus switches, if sets to 0, the buses will be fused like before, if larger than
            0 a branch will be created for the switch which has also effects on the bus mapping

        **name** (list of str, default None) - The name for this switch

        **in_ka** (float, default None) - maximum current that the switch can carry
            normal operating conditions without tripping

    OUTPUT:
        **sid** - List of switch_id of the created switches

    EXAMPLE:
        create_switches(net, buses=[0, 1], element=1, et='b', type="LS", z_ohm=0.1)

        create_switches(net, buses=[0, 1], element=1, et='l')

    """
```

## create_shunt

```python
def create_shunt(
    net: pandapowerNet,
    bus: Int,
    q_mvar: float,
    p_mw: float = 0.,
    vn_kv: Optional[float] = None,
    step: int = 1,
    max_step: int = 1,
    name: Optional[str] = None,
    step_dependency_table: bool = False,
    id_characteristic_table: Optional[int] = None,
    in_service: bool = True,
    index: Optional[Int] = None,
    **kwargs
) -> Int:
    """
    Creates a shunt element.

    INPUT:
        **net** (pandapowerNet) - the pandapower network in which the element is created

        **bus** (int) - index of the bus the shunt is connected to

        **p_mw** (float) - shunt active power in MW at v = 1.0 p.u. per step

        **q_mvar** (float) - shunt reactive power in MVAr at v = 1.0 p.u. per step

    OPTIONAL:
        **vn_kv** (float, None) - rated voltage of the shunt. Defaults to rated voltage of connected bus, since this \
            value is mandatory for powerflow calculations. If it is set to NaN it will be replaced by the bus vn_kv \
            during power flow

        **step** (int, 1) - step of shunt with which power values are multiplied

        **max_step** (int, 1) - maximum allowed step of shunt

        **name** (str, None) - element name

        **step_dependency_table** (boolean, False) - True if shunt parameters (p_mw, q_mvar) must be adjusted \
            dependent on the step of the shunt. Requires the additional column "id_characteristic_table". \
            The function pandapower.control.shunt_characteristic_table_diagnostic can be used for sanity checks. \
            The function pandapower.control.create_shunt_characteristic_object can be used to create \
            SplineCharacteristic objects in the net.shunt_characteristic_spline table and add the additional column \
            "id_characteristic_spline" to set up the reference to the spline characteristics.

        **id_characteristic_table** (int, None) - references the index of the characteristic from the lookup table \
                                                 net.shunt_characteristic_table

        **in_service** (boolean, True) - True for in_service or False for out of service

        **index** (int, None) - force a specified ID if it is available. If None, the index one higher than the \
                                highest already existing index is selected.

    OUTPUT:
        **index** (int) - the unique ID of the created shunt

    EXAMPLE:
        create_shunt(net, 0, 20)
    """
```

## create_shunts

```python
def create_shunts(
    net: pandapowerNet,
    buses: Sequence,
    q_mvar: float | Iterable[float],
    p_mw: float | Iterable[float] = 0.,
    vn_kv: Optional[float | Iterable[float]] = None,
    step: int | Iterable[int] = 1,
    max_step: int | Iterable[int] = 1,
    name: Optional[Iterable[str]] = None,
    step_dependency_table: bool | Iterable[bool] = False,
    id_characteristic_table: Optional[int] | Iterable[Optional[int]] = None,
    in_service: bool | Iterable[bool] = True,
    index = None,
    **kwargs
) -> npt.NDArray[np.array]:
    """
    Creates a number of shunt elements.

    INPUT:
        **net** (pandapowerNet) - The pandapower network in which the element is created

        **buses** (list of ints) - bus numbers of buses to which the shunts should be connected to

        **p_mw** (list of floats, 0) - shunts' active power in MW at v = 1.0 p.u.

        **q_mvar** (list of floats) - shunts' reactive power in MVAr at v = 1.0 p.u.

    OPTIONAL:
        **vn_kv** (list of floats, None) - rated voltage of the shunts. Defaults to rated voltage of connected bus, since this \
            value is mandatory for powerflow calculations. If it is set to NaN it will be replaced by the bus vn_kv \
            during power flow

        **step** (list of ints, 1) - step of shunts with which power values are multiplied

        **max_step** (list of ints, 1) - maximum allowed step of shunts

        **name** (list of strs, None) - element name

        **step_dependency_table** (list of booleans, False) - True if shunt parameters (p_mw, q_mvar) must be \
            adjusted dependent on the step of the shunts. Requires the additional column "id_characteristic_table". \
            The function pandapower.control.shunt_characteristic_table_diagnostic can be used for sanity checks. \
            The function pandapower.control.create_shunt_characteristic_object can be used to create \
            SplineCharacteristic objects in the net.shunt_characteristic_spline table and add the additional column \
            "id_characteristic_spline" to set up the reference to the spline characteristics.

        **id_characteristic_table** (list of ints, None) - references the index of the characteristic from the lookup \
                                                          table net.shunt_characteristic_table

        **in_service** (list of booleans, True) - True for in_service or False for out of service

        **index** (list of ints, None) - force a specified ID if it is available. If None, the \
                                         index one higher than the highest already existing index is selected.

    OUTPUT:
        **index** (list of ints) - the list of IDs of the created shunts

    EXAMPLE:
        create_shunts(net, [0, 2], [20, 30])
    """
```

## create_shunt_as_capacitor

```python
def create_shunt_as_capacitor(
    net: pandapowerNet,
    bus: Int,
    q_mvar: float,
    loss_factor: float,
    **kwargs
) -> Int:
    """
    Creates a shunt element representing a capacitor bank.

    INPUT:

        **net** (pandapowerNet) - The pandapower network in which the element is created

        **bus** (int) - index of the bus the shunt is connected to

        **q_mvar** (float) - reactive power of the capacitor bank at rated voltage

        **loss_factor** (float) - loss factor tan(delta) of the capacitor bank

    OPTIONAL:
        same as in create_shunt, keyword arguments are passed to the create_shunt function

    OUTPUT:
        **index** (int) - the unique ID of the created shunt
    """
```

## create_impedance

```python
def create_impedance(
    net: pandapowerNet,
    from_bus: Int,
    to_bus: Int,
    rft_pu: float,
    xft_pu: float,
    sn_mva: float,
    rtf_pu: Optional[float] = None,
    xtf_pu: Optional[float] = None,
    name: Optional[str] = None,
    in_service: bool = True,
    index: Optional[Int] = None,
    rft0_pu: Optional[float] = None,
    xft0_pu: Optional[float] = None,
    rtf0_pu: Optional[float] = None,
    xtf0_pu: Optional[float] = None,
    gf_pu: Optional[float] = 0,
    bf_pu: Optional[float] = 0,
    gt_pu: Optional[float] = None,
    bt_pu: Optional[float] = None,
    gf0_pu: Optional[float] = None,
    bf0_pu: Optional[float] = None,
    gt0_pu: Optional[float] = None,
    bt0_pu: Optional[float] = None,
    **kwargs
) -> Int:
    """
    Creates an impedance element in per unit (pu).

    Parameters
    ----------
    net : pandapowerNet
        The pandapower grid model in which the element is created.

    from_bus : int
        The starting bus of the impedance element.

    to_bus : int
        The ending bus of the impedance element.

    rft_pu : float
        The real part of the impedance from 'from_bus' to 'to_bus' in per unit.

    xft_pu : float
        The imaginary part of the impedance from 'from_bus' to 'to_bus' in per unit.

    sn_mva : float
        The rated power of the impedance element in MVA.

    rtf_pu : float, optional
        The real part of the impedance from 'to_bus' to 'from_bus' in per unit. Defaults to `rft_pu`.

    xtf_pu : float, optional
        The imaginary part of the impedance from 'to_bus' to 'from_bus' in per unit. Defaults to `xft_pu`.

    name : str, optional
        The name of the impedance element. Default is None.

    in_service : bool, optional
        The service status of the impedance element. Default is True.

    index : int, optional
        The index of the impedance element. Default is None.

    rft0_pu : float, optional
        The zero-sequence real part of the impedance from 'from_bus' to 'to_bus' in per unit. Default is None.

    xft0_pu : float, optional
        The zero-sequence imaginary part of the impedance from 'from_bus' to 'to_bus' in per unit. Default is None.

    rtf0_pu : float, optional
        The zero-sequence real part of the impedance from 'to_bus' to 'from_bus' in per unit. Default is `rft0_pu`.

    xtf0_pu : float, optional
        The zero-sequence imaginary part of the impedance from 'to_bus' to 'from_bus' in per unit. Default is `xft0_pu`.

    gf_pu : float, optional
        Conductance at the 'from_bus' in per unit. Default is 0.

    bf_pu : float, optional
        Susceptance at the 'from_bus' in per unit. Default is 0.

    gt_pu : float, optional
        Conductance at the 'to_bus' in per unit. Defaults to `gf_pu`.

    bt_pu : float, optional
        Susceptance at the 'to_bus' in per unit. Defaults to `bf_pu`.

    gf0_pu : float, optional
        The zero-sequence conductance at the 'from_bus' in per unit. Default is None.

    bf0_pu : float, optional
        The zero-sequence susceptance at the 'from_bus' in per unit. Default is None.

    gt0_pu : float, optional
        The zero-sequence conductance at the 'to_bus' in per unit. Defaults to `gf0_pu`.

    bt0_pu : float, optional
        The zero-sequence susceptance at the 'to_bus' in per unit. Defaults to `bf0_pu`.

    kwargs : dict, optional
        Additional arguments (for additional columns in net.impedance table).

    Returns
    -------
    int
        The index of the created impedance element.

    Raises
    ------
    UserWarning
        If required impedance parameters are missing.
    """
```

## create_impedances

```python
def create_impedances(
    net: pandapowerNet,
    from_buses: Sequence,
    to_buses: Sequence,
    rft_pu: float | Iterable[float],
    xft_pu: float | Iterable[float],
    sn_mva: float | Iterable[float],
    rtf_pu: Optional[float | Iterable[float]] = None,
    xtf_pu: Optional[float | Iterable[float]] = None,
    name: Optional[Iterable[str]] = None,
    in_service: bool | Iterable[str] = True,
    index: Optional[Int] | Iterable[Int] = None,
    rft0_pu: Optional[float | Iterable[float]] = None,
    xft0_pu: Optional[float | Iterable[float]] = None,
    rtf0_pu: Optional[float | Iterable[float]] = None,
    xtf0_pu: Optional[float | Iterable[float]] = None,
    gf_pu: Optional[float | Iterable[float]] = 0,
    bf_pu: Optional[float | Iterable[float]] = 0,
    gt_pu: Optional[float | Iterable[float]] = None,
    bt_pu: Optional[float | Iterable[float]] = None,
    gf0_pu: Optional[float | Iterable[float]] = None,
    bf0_pu: Optional[float | Iterable[float]] = None,
    gt0_pu: Optional[float | Iterable[float]] = None,
    bt0_pu: Optional[float | Iterable[float]] =None,
    **kwargs
) -> npt.NDArray[np.array]:
    """
    Creates an impedance element in per unit (pu).

    Parameters
    ----------
    net : pandapowerNet
        The pandapower grid model in which the element is created.

    from_buses : int
        The starting buses of the impedance element.

    to_buses : int
        The ending buses of the impedance element.

    rft_pu : float
        The real part of the impedance from 'from_bus' to 'to_bus' in per unit.

    xft_pu : float
        The imaginary part of the impedance from 'from_bus' to 'to_bus' in per unit.

    sn_mva : float
        The rated power of the impedance element in MVA.

    rtf_pu : float, optional
        The real part of the impedance from 'to_bus' to 'from_bus' in per unit. Defaults to `rft_pu`.

    xtf_pu : float, optional
        The imaginary part of the impedance from 'to_bus' to 'from_bus' in per unit. Defaults to `xft_pu`.

    name : str, optional
        The name of the impedance element. Default is None.

    in_service : bool, optional
        The service status of the impedance element. Default is True.

    index : int, optional
        The index of the impedance element. Default is None.

    rft0_pu : float, optional
        The zero-sequence real part of the impedance from 'from_bus' to 'to_bus' in per unit. Default is None.

    xft0_pu : float, optional
        The zero-sequence imaginary part of the impedance from 'from_bus' to 'to_bus' in per unit. Default is None.

    rtf0_pu : float, optional
        The zero-sequence real part of the impedance from 'to_bus' to 'from_bus' in per unit. Default is `rft0_pu`.

    xtf0_pu : float, optional
        The zero-sequence imaginary part of the impedance from 'to_bus' to 'from_bus' in per unit. Default is `xft0_pu`.

    gf_pu : float, optional
        Conductance at the 'from_bus' in per unit. Default is 0.

    bf_pu : float, optional
        Susceptance at the 'from_bus' in per unit. Default is 0.

    gt_pu : float, optional
        Conductance at the 'to_bus' in per unit. Defaults to `gf_pu`.

    bt_pu : float, optional
        Susceptance at the 'to_bus' in per unit. Defaults to `bf_pu`.

    gf0_pu : float, optional
        The zero-sequence conductance at the 'from_bus' in per unit. Default is None.

    bf0_pu : float, optional
        The zero-sequence susceptance at the 'from_bus' in per unit. Default is None.

    gt0_pu : float, optional
        The zero-sequence conductance at the 'to_bus' in per unit. Defaults to `gf0_pu`.

    bt0_pu : float, optional
        The zero-sequence susceptance at the 'to_bus' in per unit. Defaults to `bf0_pu`.

    kwargs : dict, optional
        Additional arguments (for additional columns in net.impedance table).

    Returns
    -------
    int
        The index of the created impedance element.

    Raises
    ------
    UserWarning
        If required impedance parameters are missing.
    """
```

## create_group

```python
def create_group(
    net: pandapowerNet,
    element_types,
    element_indices,
    name: str = "",
    reference_columns=None,
    index: Optional[int] = None,
    **kwargs
):
    """Add a new group to net['group'] dataframe.

    Attention
    ::

        If you declare a group but forget to declare all connected elements although
        you wants to (e.g. declaring lines but forgetting to mention the connected switches),
        you may get problems after using drop_elements_and_group() or other functions.
        There are different pandapower toolbox functions which may help you to define
        'elements_dict', such as get_connecting_branches(),
        get_inner_branches(), get_connecting_elements_dict().

    Parameters
    ----------
    net : pandapowerNet
        pandapower net
    element_types : str or list of strings
        defines, together with 'elements', which net elements belong to the group
    element_indices : list of list of indices
        defines, together with 'element_types', which net elements belong to the group
    name : str, optional
        name of the group, by default ""
    reference_columns : string or list of strings, optional
        If given, the elements_dict should
        not refer to DataFrames index but to another column. It is highly relevant that the
        reference_column exists in all DataFrames of the grouped elements and have the same dtype,
        by default None
    index : int, optional
        index for the dataframe net.group, by default None

    EXAMPLES:
        >>> create_group(net, ["bus", "gen"], [[10, 12], [1, 2]])
        >>> create_group(net, ["bus", "gen"], [["Berlin", "Paris"], ["Wind_1", "Nuclear1"]], reference_columns="name")
    """
```

## create_group_from_dict

```python
def create_group_from_dict(
    net,
    elements_dict,
    name: str = "",
    reference_column=None,
    index: Optional[int] = None,
    **kwargs
):
    """ Wrapper function of create_group(). """
```
