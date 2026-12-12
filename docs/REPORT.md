# Phase 18–22 verification

The release adds shadow casting and receiving, dock shutters, edge rails, pallet markings and robot lighting details. Three.js loads separately on desktop. The production build passed with a bundle size warning. WebGL2 rendering still needs a compatible GPU/browser check. The test browser could not create a context. The hosted preview switched to an isometric SVG and passed manual Start, Step and Pause checks. Mobile layout was not tested on a physical device.

The Python suite ran 22 tests, 21 passed and one training test skipped because the training dependencies were unavailable. Tests cover anonymous access, incorrect passwords, throttling, viewer restrictions, cross-origin logout, session expiry and revocation as well as warehouse behavior. An isolated real HTTP run verified login, the compiled dashboard assets, 90 deliveries with 171 accepted routes and 26 fallbacks, then logout. See tests22.txt and http22.txt.

The three shipped archives are identified by SHA-256. NumPy reads just the actor weights. A bounded cache reuses scores for the same relative goal and local traversability. Each decision reapplies occupancy and visited-cell masks. Custom training models use the original SB3 loader. Optimization changes CPU inference cost and leaves the weights unchanged.

On seeds 10000–10999 with ppo-42-c7f2c267, all 1,000 cached paths matched the uncached NumPy paths. 879 proposals matched the optimal length. A* replaced 121 longer routes, producing 14,534 guarded steps. One timing sample took 221.12 ms uncached, 141.26 ms with a cold cache and 90.00 ms warm. Timing excludes A* evaluation and depends on hardware. See performance22.json. This comparison does not measure training improvements.

The hosted worker passed 27 deterministic runs across 3 workload sizes and 9 seeds. Checks covered rack exclusion, unique robot cells, no head-on swaps, and completion within 500 ticks. The packaged worker handled 20 deliveries in 162 ticks with seed 42. The deployment service reported success. The private URL showed the ChatGPT login gate. Controls were checked in the preview.

Windows execution, Docker build, hardware WebGL, GPU training, mobile device testing and a production load or security audit remain unverified. The older Phase 15 evidence is retained separately.
