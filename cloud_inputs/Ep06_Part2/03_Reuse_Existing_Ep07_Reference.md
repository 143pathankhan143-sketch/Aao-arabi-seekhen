# Third input: reuse the existing Ep07 reference

Download the already-uploaded [Ep07 reference ZIP](../../Aao_Arabi_Seekhen_Cloud_03_Ep07_Reference.zip) instead of uploading a second 13.84 MB copy.

Its sole MP4 is inside `Aao_Arabi_Seekhen_Ep06_Part1_Cloud/reference/`. After extracting the two Part 2 ZIPs, copy **that MP4 only** into `Aao_Arabi_Seekhen_Ep06_Part2_Cloud/reference/Ep07_demo_visual_reference.mp4`.

Example, run from the directory where all ZIPs were extracted:

```bash
mkdir -p Aao_Arabi_Seekhen_Ep06_Part2_Cloud/reference
cp Aao_Arabi_Seekhen_Ep06_Part1_Cloud/reference/Ep07_demo_visual_reference.mp4 \
   Aao_Arabi_Seekhen_Ep06_Part2_Cloud/reference/Ep07_demo_visual_reference.mp4
sha256sum Aao_Arabi_Seekhen_Ep06_Part2_Cloud/reference/Ep07_demo_visual_reference.mp4
```

Expected MP4 SHA-256: `1deae07634e2ba08db9bf17f7bfe7dea0095cd4240b415fc875506eb04c8b745`.

The project brief describes extracting three **Part 2** ZIPs; this instruction **replaces its third-ZIP step only**. The resulting Part 2 folder is the same. This reference is **visual only**: do not use its audio, script, or branding as Part 2 lesson content.
