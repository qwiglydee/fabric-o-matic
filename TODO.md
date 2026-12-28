# TODO

## Research

### Modeling

Construct trivial model with minimal points and geometric parameters.

Simulate fabric with cosserat simulation (PyElastic). Fit B2Splines to it with physical/principled paramaters.

Investigate ways of non-linear stretching/shearing.

## Development

### Math

- optimize projection to "almost straight" curves with linear approximation and newton steps
- something similar with "vertical folds" 

### Yarn

Core math for yarn generation

- [x] Generic b-spline stuff
- [x] Field mapping
    - [x] Bezier segment
    - [x] Bspline continuous
- [x] Normal mapping
    - [x] yarn course
    - [x] yarn thickness
- [x] UV unwrapping
    - [x] flat
    - [x] circle profile
- [x] UV Twisting
    - [x] shearing
    - [x] tilting
- [x] Generate textures themselves
    - [x] striding/twisting
- [x] Overlay on elevation
- [ ] Ambient occlusion
    - [x] for parallel strands
    - [ ] for weaving knots
    - [ ] for knitting knots

### Fabric

Trivial geometric model.

Weaving:

- [ ] plain checkerboard
- [ ] twill formula
- [ ] jacquard bitmap
- [ ] gagnagrunnur textilmidstod

Knitting:

- [ ] plain stockinette/reverse
- [ ] welting
- [ ] ribbing
- [ ] basket

## Lab

- widgets:
    - restore field sampler widget (without callbacks just samples trait)
- fully migrate to Jupyter Lab
    - git integration
    - langauge server
    - formatter
- pyproject.toml to reproduce env
    - script to run or setup kernel with PYTHONPATH
    - maybe a .desktop file