# Quantum Teleportation

This is a short visual walkthrough of the teleportation program of this project. 

The goal of this project was to understand and have a firm grasp on how quantum computing acutally works.
With such a demanding and continuosly subject, it raised question in my head that could not go unanswered.

Alice has a qubit in some state, arbitrary named the payload. She wants Bob to end
up with that exact state, without sending the qubit itself. She can only
send classical bits. Teleportation is made possible with one shared entangled
pair plus 2 classical bits. The qubit never travels, only the two classic bits do.

---

## 1. What the program does

![protocol flow](images/02_protocol_flow.png)

Alice prepares the payload, entangles with Bob ahead of time, does a joint
measurement on her two qubits, and sends the two resulting bits to Bob.
Bob uses those bits to rebuild the state on his qubit.

---

## 2. The circuit

![circuit](images/01_circuit.png)

Left to right:

1. `ry(theta)` prepares the payload on q0.
2. `h` on q1 then `cx` q1 to q2 builds the entangled Bell pair. Alice keeps
   q1, Bob keeps q2.
3. `cx` q0 to q1 then `h` on q0 is Alice's Bell measurement, read into crz
   and crx.
4. The two `If` boxes are Bob's corrections on q2, driven by the classical
   bits.
5. `ry(-theta)` then measure into `out` verifies the result.

Note: q0's bit drives the Z correction, q1's bit drives the X correction.

---

## 3. What the H gate does

![what H does](images/A_what_H_does.png)

A qubit at `|0>` is an arrow pointing straight up. H tips it onto the
equator, an even 50/50 mix of 0 and 1. That is the whole job of H: turn a
definite qubit into a spinning coin that has not landed yet.

---

## 4. How 1 H and 1 CX make entanglement

![entanglement](images/B_entanglement.png)

This is one of the question that I had most problems with imaginig. But thanks to countless of videos and AI models, I could get a grasp on how this happens and what it actually means.

The Bell pair needs only one H and one CX (the second H in the circuit
belongs to Alice's measurement, not to entangling).

- Start `|00>`: one possible outcome.
- H on the control: the control is now 50/50, but the target is still 0 no
  matter what. Independent, not yet entangled.
- CX: flips the target when the control is 1. Now only the diagonal
  survives, `00` and `11`. The two qubits are locked together, always
  equal. Measure one and you instantly know the other. That is
  entanglement.

---

## 5. The disguises

![disguises](images/C_disguises.png)

The disguises is another main area where I had problems understanding, but with this schema, paired with the spherical representation of all 3 qbits, I can confidently say that the disguises are just the same payload of the initial qbit passed through other gates, one flips the X axis, another one flips the Z axis, but in essence, it's the same payload.


| Alice's bits (q0, q1) | What Bob holds              |
|-----------------------|-----------------------------|
| 0, 0                  | true payload, no flip       |
| 0, 1                  | payload flipped up/down (X) |
| 1, 0                  | payload flipped left/right (Z) |
| 1, 1                  | payload flipped both ways   |

Every disguise is the same arrow, just flipped. X flips it up/down, Z flips
it left/right.

Bob's correction applies the exact inverse flips: `cx(1,2)` undoes the
up/down flip when q1 is 1, `cz(0,2)` undoes the left/right flip when q0 is
1. A flip undone by the same flip lands back on the original, so all four
disguises fold back onto the one true payload.

Bob never needs to know the arrow's angle. The two bits tell him which
flips to undo, and that is enough.

---

## 6. How the state moves

![state evolution](images/03_state_evolution.png)

Four stages and three qubits each:

- Stage 0: the payload sits on q0, q1 and q2 point up at `|0>`.
- Stage 1: entangling q1 and q2 sends their individual arrows to the
  center. A dot at the center means the qubit has no state of its own, the
  signature of entanglement.
- Stage 2: Alice mixes q0 in, all three land at the center.
- Stage 3: the corrections rebuild the exact payload on q2. Compare q2 here
  to q0 at stage 0, they are identical (verified: fidelity 1.0).

The payload was never lost during the center stages. It was stored in the
correlations between the qubits, then pulled back out by the corrections.

---

## 7. The result

![result histogram](images/04_result_histogram.png)

The `out` bit reads 0 when teleportation worked. Ideal simulation is 100
percent 0. My own Measurements gave the results {'0': 3858, '1': 238}. Which would translate to ~94% success and ~6% error. The error rate is not present because of the flaws in the logic of the program, but more likely because of the harware noise and measurements errors.

Although the results may seem way off for the latest technology, AI models predicted the success at around 91%. So the inference using real IBM computers had a higher success rate than what was initialy expected.

---

## 8. How I understood it

Plain version, no math:

- Entanglement is a shared link between two qubits that are made to always agree.
- Alice smashes her payload into her half of the link and measures. This
  does not read the payload, it scrambles it into two random bits and
  pushes the payload onto Bob's half in a disguised form. Some sort of encryption to some extent.
- The disguise is one of four simple flips, and Alice's two bits say which.
- Bob undoes those flips and gets the exact payload back.
- The state moved, but only two classical bits were sent. The qubit itself
  never traveled.

