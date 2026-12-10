# TODO

## Refactoring

- widgets
    - colorbar selector (inc invisible objs for fake colorscales)
    - restore field sampler widget (without callbacks just samples trait)
    - fix datapicker for texture w/out attr (use '@' in custom data for lattice)
- projecting:
    - handle extreme cases
    - handle reduced subcases with optimized calc
- demo
    - generate sample yarn data textures
    - combine and render in Blender

## Lab

- migrate to Jupyter Lab
    - git integration
    - langauge server
    - formatter
- pyproject.toml to reproduce
- script to run or setup kernel with PYTHONPATH

## Research

- explore linear approximation for almost flat segments
- explore effect of tolerance when comparing coefficients with zeros

## Yarn

Base math for yarn generation

- [+] Generic b-spline stuff
- [+] Field mapping
    - [+] Bezier segment
    - [+] Bspline continuous
- [+] Normal mapping
    - [+] yarn course
    - [+] yarn thickness
- [+] UV unwrapping
    - [ ] flat
    - [ ] circle profile
- [+] Generate textures themselves

## Structue

Generation of 3D splines from patterns.

- minimal plausible control points
- manual adjustment of geometry, no bother for UX

Weaving:

- [ ] plain checkerboard
- [ ] twill formula
- [ ] jaquard image

Knitting:

- [ ] plain stockinette/reverse
- [ ] welting (garter)
- [ ] ribbing
- [ ] basket

## Elastic

Build elastic model with cosserat simulation (PyElastic) and fit splines approximation to it.

- Model yarn knots with for all possible knots/cells with natural textile parameters of thickness, stiffness
- Fit approximation to B(2)-splines with some principled parameters
