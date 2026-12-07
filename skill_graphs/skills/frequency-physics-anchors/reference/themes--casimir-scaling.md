# Casimir force: established form, verified scaling routes, ledger bound

Status: **ESTABLISHED** (row S2; citations verified against primary sources, 2026-12-06).

**The settled physics.** Ideal parallel plates in vacuum, separation d:

- Energy per unit area: |E/A| = π²ħc / (720 d³)
- Pressure: P = π²ħc / (240 d⁴) (attractive)

Magnitudes (derived): at d = 1 µm, P ≈ 1.3 mPa (negligible); at d = 100 nm, P ≈ 13 Pa; at d = 10 nm, P ≈ 0.13 MPa — comparable to material strength. This is the MEMS/NEMS stiction problem: a real industrial manifestation of Casimir scaling. Sphere–plate geometry (proximity force approximation): F ∝ R/d³.

**The ledger bound.** The force is conservative: it derives from a potential; a closed cycle of plate separations returns to the start state with zero net work. Net energy extraction from a Casimir cycle is **EXCLUDED-BY-CONSERVATION** (`ledger--conservation-exclusions.md`); the real payoff is actuation, sensing and control.

**Verified scaling routes** (four distinct papers; the library shorthand once conflated items 3 and 4):

1. Svetovoy, Moktadir, Elwenspoek & Mizuta, *EPL* **96**, 14006 (2011) [arXiv:1108.3856] — "Tailoring the thermal Casimir force with graphene": the force can vary **a few times** with graphene bandgap/Fermi level. (The library's earlier "~5×" was the upper-end reading; softened to the paper's wording at verification.)
2. Abbas, Guizal & Antezza, *Phys. Rev. Lett.* **118**, 126101 (2017) [arXiv:1703.00051] — strong thermal and electrostatic manipulation of the Casimir force in graphene multilayers.
3. Song, Liu, Jia, Li & Chang, *Nanomaterials* **12**, 2168 (2022) [PMC9268506] — modulation of the Casimir force between graphene-covered hyperbolic materials.
4. *J. Appl. Phys.* **138**, 213103 (2025) — modulation of the Casimir force via graphene-plasmon / SiC surface-phonon-polariton coupling.

**Paired ledger prediction.** If a Casimir-cycle device ever claims net output: meter the plate-separation cycle, the electrical load and the actuation energy; conservation requires actuation + stored energy ≥ output. First test is a cheap tabletop setup (spring membrane + capacitive readout + calibrated load).

Scope: secondary-source and not-yet-verified items (blog reports, news coverage of switching experiments, recent amplification reports) remain flagged "verify before use" in the system of record and are not carried here.
