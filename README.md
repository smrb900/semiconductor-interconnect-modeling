# Thin-film interconnect and liner trade-offs

An illustrative semiconductor materials calculation comparing the effect of layer geometry and resistivity on idealized sheet resistance. It is motivated by the author's interest in Cu interconnects and barrier/liner materials such as TaN, Ru and Co.

## Modeling approach

For a film of thickness t and resistivity ρ, sheet resistance is Rₛ = ρ/t. In an idealized stack with perfectly coupled conducting layers, their sheet conductances add. The model allows independent thickness and resistivity assumptions for the main conductor and liner.

```bash
python film.py --width 30 --height 40 --liner 2
python -m unittest discover -s tests
```

The output compares conductor cross-sectional area and idealized resistance per micrometer with and without a conformal liner on the bottom and sidewalls. Defaults use illustrative resistivity assumptions; no material has been experimentally qualified.

## Illustrative output

Under the default assumed geometry (30 × 40 nm cross-section, 2 nm liner), the model predicts 988 nm² conductor area and 19.41 Ω/µm ideal stack resistance versus 16.67 Ω/µm for the unlined reference. This is a sensitivity calculation, not validation of a real material or process.

## Scope

This is a standalone engineering model, **not** a reproduction of a previous DFT interface calculation, a foundry process model or measured thin-film data. It neglects scattering, grain boundaries, roughness, interface resistance, contact resistance and process-dependent microstructure. These effects are important at nanometer dimensions. Real liner selection also depends on diffusion-barrier performance, reliability and integration constraints.

Author: Samir Bayramzada.
