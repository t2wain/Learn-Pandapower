# Load Flow

When you execute:

```python
pp.runpp(net)
```

pandapower performs approximately:

```txt
pandapowerNet
       ↓
PPC conversion
       ↓
Ybus construction
       ↓
Newton-Raphson iteration
       ↓
Jacobian construction
       ↓
Solve correction vector
       ↓
Convergence check
```

The Jacobian exists temporarily inside the solver.

# Internal Structures

After a successful load flow you can inspect:

```python
pp.runpp(net)

ppc = net["_ppc"]

print(ppc.keys())

// Typical output:
dict_keys([
    'bus',
    'branch',
    'gen',
    'baseMVA',
    'internal'
])

```

This is the PYPOWER-format model used internally.

# Internal Newton-Raphson Data

Often you'll find:

```python
ppc["internal"]

print(ppc["internal"].keys())

dict_keys([
    'Ybus',
    'Yf',
    'Yt',
    'V',
    'pv',
    'pq',
    'ref'
])
```

# Is the Jacobian Stored?

```python
ppc["internal"]["J"]
```

typically does not exist after convergence.

# Option 1: Run the PYPOWER Solver Directly

Pandapower's NR algorithm comes from PYPOWER.

The Jacobian is created inside:

- newtonpf.py
- dSbus_dV.py

functions.

If your goal is educational, you can call the underlying routines directly.

# Option 2: Build the Jacobian Yourself

After a load flow:

```python
pp.runpp(net)

// extract
net["_ppc"]["internal"]
```

- Ybus
- V
- pv
- pq

and assemble the Jacobian exactly as described in:

- Tinney & Hart NR formulation
- MATPOWER Technical Notes
- PYPOWER implementation

This is actually a very good learning exercise.

# Option 3: Monkey-Patch the Solver

For research purposes, some users modify:

- pandapower/pypower/newtonpf.py

to save the Jacobian at every iteration.

Something like:

```python
jacobians.append(J.copy())
```

inside the iteration loop.

Then you can inspect:

- J(0)
- J(1)
- J(2)
- ...

Pandapower forms exactly this matrix internally.

- The NR state vector

$$x = \begin{pmatrix} \theta_2 \\ ​V_2​ \end{pmatrix}$$

- Mismatch vector

$$\Delta F = \begin{pmatrix} \Delta P_2 \\ \Delta Q_2 \end{pmatrix}$$

- Jacobian

$$J = 
\begin{pmatrix} 
    \frac{\partial​ P_2 }{\partial \theta_2} && 
    \frac{\partial​ P_2 }{\partial V_2} \\
    \frac{\partial​ Q_2 }{\partial \theta_2} && 
    \frac{\partial​ Q_2 }{\partial V_2} \\
\end{pmatrix}$$

# max_iteration

The max_iteration parameter controls when Newton-Raphson stops, but pandapower does not expose intermediate iteration data.

```python
pp.runpp(
    net,
    algorithm="nr",
    max_iteration=1
)
```

It means:

> "Allow at most one NR iteration before declaring convergence failure."

In most cases you'll get something like:

- LoadflowNotConverged

because one iteration is insufficient for convergence.

## What Happens Internally

Internally the Newton-Raphson loop looks approximately like:

```python
for i in range(max_iteration):

    J = build_jacobian(...)

    mismatch = calculate_mismatch(...)

    dx = solve(J, mismatch)

    update_voltage(dx)

    if converged:
        break
```

The Jacobian exists during each iteration:

```txt
Iteration 0 → J0
Iteration 1 → J1
Iteration 2 → J2
...
```
but is not saved.

## Approach 1: Patch newtonpf.py

The NR implementation resides in the PYPOWER-based solver used by pandapower.

Conceptually you'll find code like:

```python
J = create_jacobian_matrix(...)
```

inside the iteration loop.

Add:

```python
jacobians.append(J.copy())
```

Then after the power flow:

- jacobians[0]
- jacobians[1]
- jacobians[2]

contain the Jacobians for each iteration.

## Approach 2: Reconstruct the Jacobian Yourself

After:

```python
pp.runpp(net)
```

you can access:

```python
internal = net["_ppc"]["internal"]

Ybus = internal["Ybus"]
V    = internal["V"]
pv   = internal["pv"]
pq   = internal["pq"]
```

Those are exactly the quantities used to form the Jacobian.

You can then compute:

$$\frac{\partial​ P }{\partial \theta}, 
\frac{\partial​ P }{\partial V}, 
\frac{\partial​ Q }{\partial \theta}, 
\frac{\partial​ Q }{\partial V}$$

just like MATPOWER/PYPOWER does.

This is actually a very good exercise because you'll directly connect:

```txt
Power Flow Theory
      ↓
Ybus
      ↓
Mismatch Equations
      ↓
Jacobian
      ↓
State Update
```