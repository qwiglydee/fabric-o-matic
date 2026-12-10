# TODO

## Refactoring

- widgets
    - add colorbar selection into PlotLayers (in separate list additional list)
    - restore field sampler widget (without callbacks just samples trait)
    - fix datapicker for texture w/out attr (use '@' data field to spec grid)
- projecting:
    - restore
    - vectorize all calculations
        - use new field data
    - handle extreme cases with v_a =0 and v_t = 0
    - handle almost extreme with v_a ~= 0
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
