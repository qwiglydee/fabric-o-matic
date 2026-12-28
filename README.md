# Fabric-o-Matic

Computational model of yarn in fabric for procedural texture generation.

![[cover.png]](img/cover.png)


## The General Concept

Geometry of yarn in fabric is quite predictable and determined mainly by weaving/knitting pattern. Such geometry can be computed locally, without considering whole fabric space. Visual characteristics of yarn can be constructed from pure math, without building any axpensive geometry. Potentially, it could be performed on the fly in real time or nearly real time.

The main idea is to model yarn as (infinite) B-splines with semicircular profile. The yarn supposed to bend in tangential plane of surface and slightly pitch above/below it without rolling/twisting.  

Such model could be used to generate textures for woven fabric of various schemes, flat knitted fabric, chainmail, basketweaving, fishnet materials. And also some structures of separate threads such as lacing or cross-stitching. But not for extreme cases like crocheting, amigurumi, macrame. 
It supports different level of detail, from simple bending stripes to bumped pipes with micro-textured fibers.

## Status

The project is still in "research" phase, approaching 'proof of concept' stage.
All implementation is highly experimental. 

### Research

- Fabric
    - ✔️ model of a single spline segment
    - ✔️ general projective field computation
    - ➖ unimplemented/lost ideas of generating infinite fabric structures
    - 〰️ explore multilayered/overlapped/dense structures (tapestry)
    - ❌ tricot doesn't make any sense tho
- Elasics
    - 〰️ explore physically accurate model (cosserat rods) for structures of knots and fit splines to it   
    - 〰️ explore non-linear stretching/shearing (preserving thickness and stitch lengths)
- Visuals
    - ✔️ math for most base features (alpha mask, normap, heightmap, uvwrap, uv-twist) 
    - ➖ still missing ambient occlusion in knots (because no knots yet)
    - 〰️ maybe generating tangential space to grow hair

### Development

- Generation of axial splines
    - ➖ needs pre-creating randomly or manually
- Projecting splines onto surface
    - ✔️ implemented in Lab
    - ➕ embedded the same code in Blender with texture baking
- Overlaying multiple yarns
    - ➕ draft implementation with hard mask in Lab
    - ➕ draft implementation in Blender shader nodes
- Reconstructing projective field
    - ✔️ implemented in Lab
    - ➕ embedded the same code in Blender with texture baking
- Rendering surface texture
    - ✔️ implemented math in Lab
    - ✔️ implemented shader nodes in Blender 

## Examples

The examples are rendered in Blender.
All the splines were created and aligned manually. 
Computation uses prototype code from Lab, embedded into Blener and involves baking data textures, lots of them.

![[example1]](img/example1.jpg)

![[example2]](img/example2.jpg)
![[example3]](img/example3.jpg)
