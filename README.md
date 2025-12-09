# Photonic Circuit Emulator

## Overview

This program emulates a simplified photonic circuit consisting of emitters, receivers, mirrors, and photons moving across a 2D board.
Users can configure the board layout, place components, and optionally run the circuit to observe photon movement, absorption, and energy accumulation.

The system is modular, with each feature implemented in dedicated classes and modules.


## Features
### 1. SET-MY-CIRCUIT

Allows construction of a circuit board with emitters (A–J) and receivers (R0–R9).
Includes:

BoardDisplayer: manages internal 2D character board.

Emitter: stores symbol, position, frequency, direction.

Receiver: stores symbol, position, energy, photon count.

LaserCircuit: manages all components and board consistency.

Supports full error-checking:

Out-of-bounds positions

Duplicate symbols

Cell occupancy conflicts

Strict instance-type validation

The board can then be printed in ASCII using borders.


### 2. GET-MY-INPUTS

Parses user input to construct a custom circuit interactively.
Implements:

parse_size

parse_emitter

parse_receiver

Provides detailed validation and error messages for malformed or invalid inputs, including:

Missing tokens

Non-integer coordinates

Negative values

Symbols outside allowed ranges

The initialise_circuit function repeatedly prompts the user until valid entries are provided.


### 3. RUN-MY-CIRCUIT

Simulates photon emission and propagation.
Steps executed:

Load pulse sequence from /home/input/pulse_sequence.in

Emit photons from all emitters

Move all photons every nanosecond

Detect receiver collisions

Absorb photons, compute energy using Planck-based conversion

Track activation order and timestamps

Print board state every 5ns

Halt when all photons are absorbed

Energy and activation information are summarised at completion.

Includes:

Photon movement with boundary constraints

Interaction logic for emitters, receivers, and later mirrors

Time-based simulation controlled by a tick counter


### 4. ADD-MY-MIRRORS

Adds reflective components to the board.
Mirror types: /, \, >, ^
Mirrors alter photon direction according to defined reflection rules.

Users may add any number of mirrors until END MIRRORS is entered.
Mirrors overlay only empty cells; conflicts obey the same validation logic as emitters and receivers.

If -ADD-MY-MIRRORS flag is provided, mirrors are included during simulation; otherwise ignored.


## How to Run

1. Basic usage

```
python3 run.py
```


2. Run the full circuit

```
python3 run.py -RUN-MY-CIRCUIT
```


3. Include mirrors

```
python3 run.py -RUN-MY-MIRRORS
```


### Input Format Summary

1. Board size

```
<width> <height>
```

2. Emitter

```
<symbol A–J> <x> <y>
```

3. Receiver

```
<symbol R0–R9> <x> <y>
```

4. Mirror

```
</ or \ or > or ^> <x> <y>
```


5. Terminate input with:

```
END EMITTERS
END RECEIVERS
END MIRRORS
```


### Example Board Output
```
+------------------+
|                  |
|        B         |
|    A        0    |
|                  |
|        1         |
|                  |
+------------------+
```
