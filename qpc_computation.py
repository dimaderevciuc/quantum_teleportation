from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
import numpy as np

service = QiskitRuntimeService()
backend_name = "ibm_marrakesh"
backend = QiskitRuntimeService().backend(backend_name)

def run_on_qpu(qc, shots = 4096):
    pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
    isa = pm.run(qc)
    sampler = Sampler(mode = backend)
    job = sampler.run([isa], shots = shots)
    print(f"Job ID: {job.job_id()}")
    return job.result()

def teleportation():
    qr = QuantumRegister(3, "q")
    crz = ClassicalRegister(1, "crz")
    crx = ClassicalRegister(1, "crx")
    out = ClassicalRegister(1, "out")
    qc = QuantumCircuit(qr, crz, crx, out)

    theta = np.pi / 3
    qc.ry(theta, 0)
    qc.barrier()

    qc.h(1); qc.cx(1, 2)
    qc.barrier()

    qc.cx(0, 1); qc.h(0)
    qc.measure(0, crz)
    qc.measure(1, crx)
    qc.barrier()

    with qc.if_test((crx, 1)):
        qc.x(2)
    with qc.if_test((crz, 1)):
        qc.z(2)
    qc.barrier()

    qc.ry(-theta, 2)
    qc.measure(2, out)

    result = run_on_qpu(qc)
    print(result[0].data.out.get_counts())