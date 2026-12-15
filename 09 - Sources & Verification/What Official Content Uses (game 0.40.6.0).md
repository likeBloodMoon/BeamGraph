---
type: reference
system: qa
file: "content/vehicles/*.zip, content/levels/*.zip, gameengine.zip"
connects_from:
  - "[[index]]"
  - "[[Local Vehicle Data (beamgraph CLI)]]"
connects_to:
  - "[[Verification Ledger]]"
  - "[[How the Game Loads JBeam]]"
---

# What Official Content Uses (game 0.40.6.0)

Names and counts measured from the files of one BeamNG.drive install (version 0.40.6.0, Windows/Steam, 2026-12-12): 126 vehicle archives (125 vehicle folders plus `common`) with 5,294 JBeam files and 21,336 parts, and 21 level archives with 1,275 `items.level.json` files (152,004 object lines). Use it to check whether a key, section or class name is real and how common it is. A name that is absent here is not proof that the game rejects it, only that official content does not use it.

Only names and counts are listed. No game data is reproduced. Regenerate for your own version with `python scripts/beamgraph.py extract` and `stats`.

---

## Vehicles

### JBeam sections (top-level keys of a part)

`slotType` and `information` appear in nearly every part and are left out.

| Section | Parts |
| :--- | ---: |
| `flexbodies` | 16,428 |
| `beams` | 11,619 |
| `nodes` | 10,956 |
| `slots2` | 6,119 |
| `triangles` | 6,066 |
| `pressureWheels` | 3,899 |
| `variables` | 2,966 |
| `slots` | 2,084 |
| `props` | 1,857 |
| `controller` | 1,645 |
| `mainEngine` | 1,624 |
| `powertrain` | 1,184 |
| `components` | 1,177 |
| `sounds` | 1,145 |
| `slidenodes` | 1,126 |
| `torsionbars` | 1,083 |
| `rails` | 1,068 |
| `triggerEventLinks2` | 910 |
| `triggers2` | 909 |
| `actionsEnabled` | 825 |
| `vehicleController` | 716 |
| `glowMap` | 662 |
| `soundConfigExhaust` | 649 |
| `soundConfig` | 553 |
| `globalSkin` | 476 |
| `soundscape` | 383 |
| `gauge` | 360 |
| `skinName` | 339 |
| `differential_R` | 315 |
| `cameraExternal` | 298 |
| `n2o` | 296 |
| `refNodes` | 286 |
| `mirrors` | 271 |
| `energyStorage` | 242 |
| `gearbox` | 213 |
| `turbocharger` | 209 |
| `cargoStorage` | 187 |
| `cameraChase` | 185 |
| `torsionHydros` | 182 |
| `licenseplateFormat` | 178 |
| `hydros` | 168 |
| `clutch` | 166 |
| `torsionReactorF` | 164 |
| `differential_F` | 147 |
| `camerasInternal` | 137 |
| `input` | 135 |
| `quads` | 126 |
| `torqueConverter` | 124 |
| `hoodCatchCoupler` | 107 |
| `hoodLatchCoupler` | 100 |
| `occupantSystem` | 98 |
| `supercharger` | 97 |
| `trunkCoupler` | 91 |
| `hPattern` | 87 |
| `mainTank` | 84 |
| `analogOdometer` | 82 |
| `torsionReactorR` | 71 |
| `powertrainDamage` | 69 |
| `driveModes` | 59 |
| `mainBottle` | 58 |

### Slot tables

| Format | Parts |
| :--- | ---: |
| `slots2` | 6,119 |
| `slots` | 2,084 |

Options on `slots2` rows:

| Option | Uses |
| :--- | ---: |
| `coreSlot` | 8,978 |
| `variables` | 7,177 |
| `nodeMove` | 2,074 |
| `txt` | 1,344 |
| `ctx` | 1,344 |
| `nodeOffset` | 1,218 |
| `nodeRotate1` | 414 |
| `nodeMove1` | 117 |
| `nodeMove2` | 93 |
| `chemEnergy` | 84 |
| `burnRate` | 84 |
| `flashPoint` | 84 |
| `specHeat` | 84 |
| `nodeRotate2` | 20 |

### Powertrain device types (first column of `powertrain` rows)

| Type | Rows |
| :--- | ---: |
| `shaft` | 698 |
| `differential` | 366 |
| `torsionReactor` | 159 |
| `combustionEngine` | 153 |
| `frictionClutch` | 113 |
| `manualGearbox` | 95 |
| `torqueConverter` | 81 |
| `automaticGearbox` | 78 |
| `electricMotor` | 31 |
| `rangeBox` | 28 |
| `hydraulicPump` | 19 |
| `sequentialGearbox` | 18 |
| `splitShaft` | 13 |
| `linearActuator` | 12 |
| `dctGearbox` | 9 |
| `cvtGearbox` | 5 |
| `compressor` | 5 |
| `centrifugalClutch` | 3 |
| `hydrodynamicRetarder` | 2 |
| `multiShaft` | 1 |
| `hydraulicAccumulator` | 1 |
| `electricServo` | 1 |

### Controllers (first column of `controller` rows)

| Controller | Rows |
| :--- | ---: |
| `advancedCouplerControl` | 686 |
| `lightbar` | 142 |
| `vehicleController` | 108 |
| `propAnimation/hPattern` | 90 |
| `gauges/analogOdometer` | 80 |
| `driveModes` | 63 |
| `twoStepLaunch` | 51 |
| `shiftLights` | 50 |
| `beaconSpin` | 50 |
| `propAnimation/singleAxisLever` | 47 |
| `nitrousOxideInjection` | 40 |
| `drivingDynamics/actuators/adaptiveDampers` | 36 |
| `powerSteering` | 30 |
| `sound/linearMovement` | 29 |
| `beamNavigator` | 24 |
| `gauges/genericGauges` | 23 |
| `pneumatics/actuators` | 19 |
| `4wd` | 18 |
| `propAnimation/sequentialLever` | 18 |
| `gauges/customModules/environmentData` | 17 |
| `pneumatics/airbrakes` | 17 |
| `couplings/kingpin` | 17 |
| `drivingDynamics/actuators/electronicDiffLock` | 16 |
| `drivingDynamics/supervisors/tractionControl` | 16 |
| `gauges/customModules/combustionEngineData` | 14 |
| `bypassDampers` | 14 |
| `drivingDynamics/supervisors/slipProviders/virtualSpeedSlip` | 14 |
| `couplings/containerLockFollow` | 14 |
| `couplings/fifthwheel` | 13 |
| `pneumatics/autoLevelSuspension` | 12 |
| `linearActuators/linearActuatorTrailerFeet` | 12 |
| `propAnimation/dualAxisLever` | 11 |
| `lights/taxiLights` | 11 |
| `transbrake` | 10 |
| `pneumatics/lowAirPressureWarning` | 10 |
| `jato` | 10 |
| `drivingDynamics/CMU` | 9 |
| `drivingDynamics/sensors/sensorHub` | 9 |
| `drivingDynamics/sensors/virtualSensors` | 9 |
| `drivingDynamics/sensors/vehicleData` | 9 |

### Energy storage types

| Type | Rows |
| :--- | ---: |
| `fuelTank` | 147 |
| `n2oTank` | 58 |
| `pressureTank` | 28 |
| `electricBattery` | 10 |

### Prop functions (first column of `props` rows, top 30)

| Function | Rows |
| :--- | ---: |
| `rpmspin` | 571 |
| `steering` | 465 |
| `radiatorFanSpin` | 270 |
| `driveshaft` | 228 |
| `dummy` | 183 |
| `parkingbrake` | 166 |
| `axle_FR` | 155 |
| `axle_FL` | 155 |
| `throttle` | 149 |
| `$electric` | 145 |
| `axle_RR` | 134 |
| `axle_RL` | 134 |
| `brake` | 132 |
| `clutch` | 122 |
| `wheelspeed` | 115 |
| `fuel` | 111 |
| `rpm` | 103 |
| `watertemp` | 86 |
| `turnsignal` | 86 |
| `null` | 75 |
| `sequentialLeverY` | 74 |
| `nop` | 67 |
| `gearModeIndex` | 62 |
| `beaconSpin` | 52 |
| `wipers` | 47 |
| `oiltemp` | 46 |
| `sunvisor_L_movement` | 41 |
| `sunvisor_R_movement` | 41 |
| `driveshaft_F` | 37 |
| `driveshaft_R` | 29 |

### Option keys used in `nodes`

| Key | Uses |
| :--- | ---: |
| `group` | 44,746 |
| `selfCollision` | 25,135 |
| `nodeWeight` | 24,678 |
| `collision` | 19,023 |
| `nodeMaterial` | 11,780 |
| `frictionCoef` | 11,569 |
| `staticCollision` | 5,979 |
| `chemEnergy` | 5,790 |
| `burnRate` | 5,790 |
| `flashPoint` | 5,790 |
| `specHeat` | 5,678 |
| `smokePoint` | 5,501 |
| `selfIgnition` | 3,139 |
| `selfIgnitionCoef` | 2,615 |
| `engineGroup` | 1,971 |
| `tag` | 1,682 |
| `breakGroup` | 1,575 |
| `vkTag` | 1,350 |
| `couplerStrength` | 1,333 |
| `couplerTag` | 1,259 |
| `couplerStartRadius` | 1,196 |
| `couplerRadius` | 1,125 |
| `couplerWeld` | 816 |
| `exhaustAudioMufflingCoef` | 723 |
| `exhaustAudioGainChange` | 723 |
| `afterFireVisualCoef` | 692 |
| `afterFireAudioCoef` | 684 |
| `afterFireVolumeCoef` | 682 |
| `afterFireMufflingCoef` | 682 |
| `baseTemp` | 585 |
| `conductionRadius` | 585 |
| `vaporPoint` | 565 |
| `containerBeam` | 563 |
| `cargoGroup` | 485 |
| `nodeWeightFunction` | 429 |
| `impactGenericEvent` | 394 |
| `couplerLock` | 386 |
| `impactMetalEvent` | 297 |
| `impactPlasticEvent` | 279 |
| `isExhaust` | 211 |

### Option keys used in `beams`

| Key | Uses |
| :--- | ---: |
| `beamDeform` | 56,841 |
| `beamStrength` | 53,397 |
| `beamSpring` | 46,501 |
| `beamDamp` | 45,635 |
| `breakGroup` | 33,233 |
| `beamPrecompression` | 32,095 |
| `beamType` | 31,126 |
| `beamLongBound` | 30,500 |
| `beamShortBound` | 25,309 |
| `deformGroup` | 24,759 |
| `deformLimitExpansion` | 21,825 |
| `deformationTriggerRatio` | 20,048 |
| `optional` | 9,822 |
| `dampCutoffHz` | 6,911 |
| `beamLimitDamp` | 3,657 |
| `beamLimitSpring` | 3,609 |
| `vkTag` | 3,536 |
| `disableTriangleBreaking` | 3,515 |
| `boundZone` | 3,421 |
| `breakGroupType` | 3,420 |
| `isExhaust` | 3,054 |
| `name` | 2,650 |
| `disableMeshBreaking` | 2,531 |
| `longBoundRange` | 2,374 |
| `shortBoundRange` | 2,370 |
| `beamDampVelocitySplit` | 1,793 |
| `beamDampFast` | 1,791 |
| `beamLimitDampRebound` | 1,553 |
| `beamPrecompressionTime` | 1,437 |
| `precompressionRange` | 1,360 |
| `cargoGroup` | 1,262 |
| `beamDampRebound` | 1,240 |
| `beamDampReboundFast` | 1,092 |
| `soundFile` | 1,054 |
| `colorFactor` | 1,054 |
| `attackFactor` | 1,054 |
| `volumeFactor` | 1,054 |
| `decayFactor` | 1,054 |
| `pitchFactor` | 1,054 |
| `maxStress` | 1,054 |
| `noiseFactor` | 1,046 |
| `deformLimitStress` | 742 |
| `tag` | 731 |
| `beamDampFunction` | 549 |
| `beamSpringFunction` | 540 |

### Option keys used in `pressureWheels`

| Key | Uses |
| :--- | ---: |
| `disableMeshBreaking` | 3,271 |
| `disableHubMeshBreaking` | 3,106 |
| `hasTire` | 3,106 |
| `numRays` | 2,025 |
| `hubFrictionCoef` | 1,976 |
| `hubRadius` | 1,974 |
| `hubWidth` | 1,974 |
| `hubNodeWeight` | 1,974 |
| `hubNodeMaterial` | 1,974 |
| `hubSideBeamSpring` | 1,972 |
| `hubSideBeamDamp` | 1,972 |
| `hubTreadBeamSpring` | 1,971 |
| `hubTreadBeamDamp` | 1,971 |
| `hubPeripheryBeamSpring` | 1,971 |
| `hubPeripheryBeamDamp` | 1,971 |
| `hubBeamDeform` | 1,960 |
| `hubBeamStrength` | 1,956 |
| `wheelOffset` | 1,949 |
| `enableHubcaps` | 1,730 |
| `enableTireLbeams` | 1,510 |
| `enableTreadReinfBeams` | 1,474 |
| `enableTireReinfBeams` | 1,414 |
| `treadCoef` | 1,412 |
| `softnessCoef` | 1,410 |
| `enableTirePeripheryReinfBeams` | 1,404 |
| `enableTireSideReinfBeams` | 1,366 |
| `triangleCollision` | 1,307 |
| `frictionCoef` | 1,290 |
| `slidingFrictionCoef` | 1,290 |
| `noLoadCoef` | 1,290 |
| `loadSensitivitySlope` | 1,290 |
| `fullLoadCoef` | 1,290 |
| `radius` | 1,277 |
| `tireWidth` | 1,158 |
| `wheelSideBeamDeform` | 1,157 |
| `wheelSideBeamStrength` | 1,157 |
| `wheelTreadBeamDeform` | 1,157 |
| `wheelTreadBeamStrength` | 1,157 |
| `wheelPeripheryBeamDeform` | 1,157 |
| `wheelPeripheryBeamStrength` | 1,157 |
| `wheelSideBeamSpring` | 1,156 |
| `wheelSideBeamDamp` | 1,156 |
| `wheelSideBeamSpringExpansion` | 1,156 |
| `wheelSideBeamDampExpansion` | 1,156 |
| `wheelSideTransitionZone` | 1,156 |
| `wheelSideBeamPrecompression` | 1,156 |
| `wheelReinfBeamSpring` | 1,156 |
| `wheelReinfBeamDamp` | 1,156 |
| `wheelReinfBeamDampCutoffHz` | 1,156 |
| `wheelReinfBeamPrecompression` | 1,156 |
| `wheelTreadBeamSpring` | 1,156 |
| `wheelTreadBeamDamp` | 1,156 |
| `wheelTreadBeamDampCutoffHz` | 1,156 |
| `wheelTreadBeamPrecompression` | 1,156 |
| `wheelPeripheryBeamSpring` | 1,156 |
| `wheelPeripheryBeamDamp` | 1,156 |
| `wheelPeripheryBeamDampCutoffHz` | 1,156 |
| `wheelPeripheryBeamPrecompression` | 1,156 |
| `nodeWeight` | 1,156 |
| `nodeMaterial` | 1,156 |

### Option keys used in `triangles`

| Key | Uses |
| :--- | ---: |
| `dragCoef` | 9,459 |
| `group` | 8,869 |
| `groundModel` | 5,034 |
| `triangleType` | 3,474 |
| `liftCoef` | 1,631 |
| `stallAngle` | 1,148 |
| `breakGroup` | 1,088 |
| `externalCollisionBias` | 248 |
| `optional` | 196 |
| `disable` | 116 |
| `pressureGroup` | 60 |
| `pressurePSI` | 28 |
| `grounp` | 14 |
| `pressure` | 13 |
| `skinDragCoef` | 7 |
| `materialOverride` | 1 |

### Option keys used in `flexbodies`

| Key | Uses |
| :--- | ---: |
| `pos` | 23,843 |
| `rot` | 18,009 |
| `scale` | 17,382 |
| `deformGroup` | 10,315 |
| `deformMaterialDamaged` | 7,763 |
| `deformMaterialBase` | 7,760 |
| `deformSound` | 2,522 |
| `deformVolume` | 2,514 |
| `materialOverride` | 2,076 |
| `disable` | 463 |
| `deformationTriggerRatio` | 317 |
| `ignoreNodeOffset` | 45 |
| `nodeRotate1` | 40 |
| `nodeOffset` | 26 |

### Option keys used in `props`

| Key | Uses |
| :--- | ---: |
| `x` | 14,195 |
| `y` | 14,195 |
| `z` | 14,195 |
| `baseTranslation` | 1,857 |
| `optional` | 1,263 |
| `deformGroup` | 679 |
| `baseRotationGlobal` | 616 |
| `breakGroup` | 533 |
| `baseTranslationGlobal` | 527 |
| `disable` | 331 |
| `lightInnerAngle` | 147 |
| `lightOuterAngle` | 147 |
| `lightColor` | 147 |
| `lightCastShadows` | 147 |
| `flareName` | 147 |
| `lightRange` | 146 |
| `cookieName` | 146 |
| `lightScaling` | 145 |
| `flareScale` | 145 |
| `lightIntensityCd` | 145 |

### Option keys used in `hydros`

| Key | Uses |
| :--- | ---: |
| `inRate` | 328 |
| `outRate` | 328 |
| `beamPrecompression` | 264 |
| `factor` | 231 |
| `beamType` | 218 |
| `beamLongBound` | 218 |
| `beamShortBound` | 218 |
| `steeringWheelLock` | 182 |
| `beamSpring` | 171 |
| `beamDamp` | 171 |
| `beamDeform` | 170 |
| `beamStrength` | 170 |
| `inputSource` | 169 |
| `inLimit` | 120 |
| `outLimit` | 120 |
| `inputFactor` | 107 |
| `breakGroup` | 93 |
| `breakGroupType` | 67 |
| `deformGroup` | 31 |
| `autoCenterRate` | 20 |

### Option keys used in `torsionbars`

| Key | Uses |
| :--- | ---: |
| `spring` | 1,736 |
| `damp` | 1,735 |
| `deform` | 1,632 |
| `strength` | 1,632 |
| `precompressionAngle` | 266 |
| `vkTag` | 174 |
| `breakGroup` | 166 |
| `precompressionTime` | 138 |
| `spring2` | 121 |
| `damp2` | 121 |
| `optional` | 113 |
| `name` | 7 |
| `breakGroupType` | 2 |
| `disable` | 2 |

### Option keys used in `triggers2`

| Key | Uses |
| :--- | ---: |
| `x` | 9,151 |
| `y` | 9,151 |
| `z` | 9,151 |
| `color` | 1,291 |
| `mesh` | 637 |
| `baseTranslationGlobal` | 104 |
| `deformGroup` | 74 |
| `disable` | 54 |
| `optional` | 29 |
| `nodeMove` | 3 |

### `beamType` values

| Value | Uses |
| :--- | ---: |
| `|NORMAL` | 23,263 |
| `|SUPPORT` | 4,492 |
| `|BOUNDED` | 3,324 |
| `|ANISOTROPIC` | 112 |
| `|LBEAM` | 104 |
| `|PRESSURED` | 36 |
| `| BOUNDED` | 10 |
| `|Bounded` | 3 |

### Table headers

| Section | Header columns seen (most common first) |
| :--- | :--- |
| `nodes` | `id`, `posX`, `posY`, `posZ` |
| `beams` | `id1:`, `id2:` |
| `triangles` | `id1:`, `id2:`, `id3:`, `0`, `5`, `8` |
| `flexbodies` | `mesh`, `[group]:`, `nonFlexMaterials`, `nonRLexMaterials`, `bolide_sunvisor_mounts`, `rbonFlexMaterials`, `[groWup]:` |
| `props` | `func`, `mesh`, `idRef:`, `idX:`, `idY:`, `baseRotation`, `rotation`, `min`, `max`, `offset`, `translation`, `multiplier`, `transration`, `murtiprier` |
| `hydros` | `id1:`, `id2:` |
| `torsionbars` | `id1:`, `id2:`, `id3:`, `id4:` |
| `torsionHydros` | `id1:`, `id2:`, `id3:`, `id4:` |
| `slidenodes` | `id:`, `attached`, `tolerance`, `spring`, `strength`, `capStrength`, `railName`, `fixToRail`, `mlixToRail`, `tlixToRail`, `RailName` |
| `refNodes` | `ref:`, `back:`, `left:`, `up:`, `leftCorner:`, `rightCorner:` |
| `pressureWheels` | `name`, `group`, `node1:`, `node2:`, `nodeS`, `nodeArm:`, `wheelDir`, `hubGroup` |
| `powertrain` | `type`, `name`, `inputName`, `inputIndex` |
| `energyStorage` | `type`, `name` |
| `controller` | `fileName` |
| `triggers2` | `id`, `idRef:`, `idX:`, `idY:`, `type`, `size`, `baseRotation`, `rotation`, `translation`, `baseTranslation` |
| `triggerEventLinks2` | `triggerId:triggers2`, `triggerInput`, `inputAction`, `radialMenuIcon`, `radialMenuPath` |
| `thrusters` | `id1:`, `id2:`, `factor`, `thrustLimit`, `control` |
| `camerasInternal` | `type`, `x`, `y`, `z`, `fov`, `id1:`, `id2:`, `id3:`, `id4:`, `id5:`, `id6:` |
| `variables` | `name`, `type`, `unit`, `category`, `default`, `min`, `max`, `title`, `description`, `stepDis`, `minDis`, `maxDis` |
| `slots` | `type`, `default`, `description` |
| `slots2` | `allowTypes`, `denyTypes`, `default`, `description`, `name`, `type` |
| `rotators` | `name`, `[group]:`, `node1:`, `node2:`, `nodeArm:`, `wheelDir` |
| `cargoStorage` | `groupId`, `name`, `cargoTypes`, `capacity` |

Names seen only once or twice in this table are typos in official files, kept here because they occur, not because they work. Do not copy them: for example `nonRLexMaterials`, `rbonFlexMaterials` and `[groWup]:` (for `nonFlexMaterials` and `[group]:`), `transration`, `murtiprier`, `mlixToRail` and `RailName`.

### Materials (`*materials.json` in vehicle folders)

Top-level material keys:

| Key | Materials |
| :--- | ---: |
| `name` | 3,652 |
| `mapTo` | 3,652 |
| `class` | 3,652 |
| `Stages` | 3,652 |
| `version` | 3,200 |
| `dynamicCubemap` | 3,074 |
| `materialTag0` | 2,903 |
| `materialTag1` | 2,890 |
| `translucentBlendOp` | 1,371 |
| `alphaRef` | 1,225 |
| `translucent` | 1,020 |
| `activeLayers` | 979 |
| `translucentRecvShadows` | 496 |
| `castShadows` | 442 |
| `alphaTest` | 239 |
| `doubleSided` | 133 |
| `invertBackFaceNormals` | 110 |
| `cubemap` | 60 |
| `order_simset` | 52 |
| `translucentZWrite` | 36 |
| `materialTag2` | 33 |
| `subSurfaceIntensity` | 32 |
| `persistentId` | 11 |
| `annotation` | 10 |
| `specularStrength0` | 8 |
| `specularColor1` | 7 |
| `specularColor0` | 6 |
| `beamngDiffuseColorSlot` | 6 |
| `detailMapScale0` | 5 |
| `specularColor2` | 4 |
| `materialTag3` | 2 |

Stage keys:

| Key | Stages |
| :--- | ---: |
| `metallicFactor` | 9,234 |
| `normalMap` | 4,049 |
| `pixelSpecular` | 3,850 |
| `baseColorMap` | 3,458 |
| `roughnessFactor` | 3,291 |
| `ambientOcclusionMap` | 2,949 |
| `roughnessMap` | 2,728 |
| `clearCoatFactor` | 2,723 |
| `metallicMap` | 2,464 |
| `detailScale` | 2,159 |
| `diffuseMapUseUV` | 1,973 |
| `emissiveFactor` | 1,960 |
| `colorPaletteMapUseUV` | 1,870 |
| `baseColorFactor` | 1,827 |
| `detailNormalMapStrength` | 1,827 |
| `instanceDiffuse` | 1,805 |
| `clearCoatRoughnessFactor` | 1,754 |
| `normalDetailMapUseUV` | 1,716 |
| `emissiveIntensityNits` | 1,701 |
| `opacityMap` | 1,658 |
| `opacityFactor` | 1,089 |
| `colorPaletteMap` | 831 |
| `metallicMapUseUV` | 812 |
| `clearCoatMap` | 665 |
| `detailNormalMap` | 654 |
| `useAnisotropic` | 555 |
| `opacityMapUseUV` | 537 |
| `emissiveMap` | 495 |
| `roughnessMapUseUV` | 476 |
| `emissive` | 403 |
| `diffuseColor` | 372 |
| `paletteMetallic` | 213 |
| `paletteRoughness` | 203 |
| `colorMap` | 189 |
| `paletteClearCoat` | 181 |
| `paletteClearCoatRoughness` | 177 |
| `specularMap` | 149 |
| `glow` | 137 |
| `clearCoatMapUseUV` | 136 |
| `paletteBaseColor` | 102 |
| `normalMapUseUV` | 91 |
| `normalMapStrength` | 73 |
| `detailMapUseUV` | 68 |
| `vertColor` | 64 |
| `specular` | 62 |
| `ambientOcclusionMapUseUV` | 60 |
| `instanceEmissive` | 56 |
| `opacityDetailMap` | 55 |
| `emissiveMapUseUV` | 49 |
| `detailRoughnessMapStrength` | 44 |
| `detailBaseColorMapStrength` | 43 |
| `retroreflectivity` | 41 |
| `detailMap` | 26 |
| `reflectivityMap` | 25 |
| `retroreflectiveColor` | 25 |
| `useAnisotropicFilter` | 24 |
| `animFlags` | 19 |
| `scrollDir` | 16 |
| `waveAmp` | 16 |
| `waveFreq` | 16 |
| `waveType` | 16 |
| `detailMetallicMapStrength` | 16 |
| `roughnessDetailMap` | 15 |
| `metallicDetailMap` | 12 |
| `detailAoMapStrength` | 12 |
| `opacityDetailMapUseUV` | 10 |
| `ambientOcclusionDetailMap` | 6 |
| `specularPower` | 6 |
| `clearCoatBottomNormalMapStrength` | 4 |
| `sequenceFramePerSec` | 3 |
| `sequenceSegmentSize` | 3 |
| `overlayMap` | 2 |
| `vertColorEmissive` | 1 |
| `` | 1 |
| `doubleSided` | 1 |

`translucentBlendOp` values:

| Value | Materials |
| :--- | ---: |
| `None` | 904 |
| `PreMulAlpha` | 454 |
| `AddAlpha` | 10 |
| `Add` | 2 |
| `Sub` | 1 |

### Configs and info files

`.pc` top-level keys:

| Key | Files |
| :--- | ---: |
| `format` | 1,760 |
| `parts` | 1,760 |
| `model` | 1,474 |
| `vars` | 1,400 |
| `mainPartName` | 1,062 |
| `mainPartPath` | 345 |
| `coupledNodes` | 73 |
| `licenseName` | 25 |
| `Configuration` | 23 |

`info.json` keys (one per vehicle folder):

| Key | Files |
| :--- | ---: |
| `Name` | 125 |
| `Author` | 125 |
| `Type` | 125 |
| `default_pc` | 88 |
| `thumbnailConfig` | 61 |
| `paints` | 59 |
| `libraryPaints` | 53 |
| `defaultPaintName1` | 53 |
| `InsuranceClass` | 51 |
| `Brand` | 50 |
| `Region` | 46 |
| `Country` | 42 |
| `Description` | 42 |
| `multiPaintSetups` | 41 |
| `Derby Class` | 38 |
| `Years` | 35 |
| `Body Style` | 32 |
| `paintCollections` | 21 |
| `Slogan` | 18 |
| `Population` | 13 |
| `defaultPaintName2` | 12 |
| `vehicleSelectorSubGroupOrder` | 11 |
| `defaultPaintName3` | 8 |
| `visualTestSkip` | 6 |
| `useSubCluster` | 5 |
| `vehicleSelectorSubCluster` | 5 |
| `vehicleSelectorSubGroup` | 4 |
| `isAuxiliary` | 4 |
| `Commercial Class` | 1 |
| `defaultMultiPaintSetup` | 1 |
| `defaultRandomPaintProbability` | 1 |
| `defaultRandomMultiPaintProbability` | 1 |

`info_<config>.json` keys (top 45):

| Key | Files |
| :--- | ---: |
| `Configuration` | 1,763 |
| `Weight` | 1,500 |
| `Value` | 1,468 |
| `Description` | 1,342 |
| `thumbnailConfig` | 1,315 |
| `Population` | 1,246 |
| `defaultPaintName1` | 1,129 |
| `BoundingBox` | 1,030 |
| `Power` | 1,030 |
| `PowerPeakRPM` | 1,030 |
| `Propulsion` | 1,030 |
| `Top Speed` | 1,030 |
| `Torque` | 1,030 |
| `TorquePeakRPM` | 1,030 |
| `Drag Times` | 1,013 |
| `Drivetrain` | 1,013 |
| `Fuel Type` | 1,013 |
| `Off-Road Score` | 1,013 |
| `Transmission` | 1,013 |
| `Weight/Power` | 1,013 |
| `Config Type` | 1,012 |
| `Induction Type` | 1,005 |
| `Performance Data` | 977 |
| `0-100 km/h` | 953 |
| `0-60 mph` | 945 |
| `100-0 km/h` | 931 |
| `60-0 mph` | 931 |
| `Braking G` | 931 |
| `vehicleSelectorSubGroup` | 909 |
| `0-100 mph` | 797 |
| `60-100 mph` | 797 |
| `Years` | 505 |
| `0-200 km/h` | 502 |
| `100-200 km/h` | 502 |
| `Body Style` | 479 |
| `defaultPaintName2` | 407 |
| `Region` | 346 |
| `InsuranceClass` | 343 |
| `defaultPaintName3` | 302 |
| `defaultMultiPaintSetup` | 302 |
| `Type` | 256 |
| `ignoreModelRandomPaintDistribution` | 254 |
| `ignoreModelRandomMultiPaintDistribution` | 254 |
| `defaultRandomPaintProbability` | 254 |
| `defaultRandomMultiPaintProbability` | 254 |

### Skia license plate templates (`*.sktemplate.json`), keys at any depth

| Key | Uses |
| :--- | ---: |
| `name` | 112 |
| `style` | 87 |
| `color` | 65 |
| `height` | 58 |
| `width` | 50 |
| `type` | 50 |
| `font` | 49 |
| `fontSize` | 49 |
| `text` | 49 |
| `position` | 43 |
| `fit` | 42 |
| `top` | 42 |
| `left` | 41 |
| `children` | 40 |
| `alignItems` | 34 |
| `justifyContent` | 34 |
| `letterSpacing` | 31 |
| `emboss` | 26 |
| `root` | 26 |
| `size` | 26 |
| `background` | 24 |
| `default` | 23 |
| `paddingLeft` | 22 |
| `paddingRight` | 22 |
| `maxLength` | 22 |
| `minLength` | 22 |
| `30-15` | 20 |
| `format` | 19 |
| `preview` | 19 |
| `file` | 19 |
| `mesh` | 19 |
| `set` | 19 |
| `texture` | 19 |
| `vars` | 19 |
| `plate` | 19 |
| `charsets` | 19 |
| `d` | 19 |
| `version` | 19 |
| `paddingBottom` | 18 |
| `paddingTop` | 18 |

### Interaction maps (`*.interaction.json`), keys at any depth

| Key | Uses |
| :--- | ---: |
| `order` | 431 |
| `title` | 431 |
| `desc` | 431 |
| `onDown` | 366 |
| `onChange` | 65 |
| `onUp` | 44 |
| `fileversion` | 35 |
| `actions` | 35 |
| `icon` | 33 |
| `isCentered` | 15 |
| `tags` | 13 |
| `direction` | 8 |
| `hoodLatchR` | 6 |
| `hoodLatchL` | 6 |
| `toggleRangebox` | 4 |
| `setRangeboxLow` | 4 |
| `setRangeboxHigh` | 4 |
| `setRangeboxModeAxis` | 4 |
| `toggle_doors` | 3 |
| `toggleTransfercase` | 3 |

---

## Levels

### Object classes in `items.level.json`

| Class | Objects |
| :--- | ---: |
| `TSStatic` | 81,964 |
| `DecalRoad` | 44,513 |
| `SpotLight` | 9,557 |
| `Prefab` | 5,292 |
| `PointLight` | 4,519 |
| `BeamNGWaypoint` | 1,476 |
| `SFXSpace` | 1,363 |
| `SimGroup` | 1,252 |
| `CameraBookmark` | 417 |
| `GroundCover` | 229 |
| `ParticleEmitterNode` | 213 |
| `Portal` | 178 |
| `BeamNGTrigger` | 170 |
| `SFXEmitter` | 139 |
| `BeamNGGameplayArea` | 135 |
| `BeamNGPointOfInterest` | 123 |
| `SpawnSphere` | 103 |
| `Zone` | 90 |
| `River` | 49 |
| `WaterBlock` | 27 |
| `LevelInfo` | 22 |
| `CloudLayer` | 22 |
| `GroundPlane` | 19 |
| `TimeOfDay` | 19 |
| `ScatterSky` | 19 |
| `Forest` | 17 |
| `TerrainBlock` | 16 |
| `ForestWindEmitter` | 16 |
| `Precipitation` | 12 |
| `WaterPlane` | 11 |
| `ForestBrushElement` | 9 |
| `OcclusionVolume` | 8 |
| `Sun` | 3 |
| `BeamNGEnvTrigger` | 1 |
| `SkyBox` | 1 |

All 152,004 lines in 1,275 files are one JSON object per line; none is wrapped in an array and none fails to parse.

### `DecalRoad` fields

| Field | Objects |
| :--- | ---: |
| `class` | 44,513 |
| `persistentId` | 44,513 |
| `__parent` | 44,513 |
| `position` | 44,513 |
| `material` | 44,513 |
| `nodes` | 44,513 |
| `improvedSpline` | 41,094 |
| `textureLength` | 40,238 |
| `renderPriority` | 34,071 |
| `distanceFade` | 33,517 |
| `startEndFade` | 31,736 |
| `detail` | 15,166 |
| `breakAngle` | 11,931 |
| `decalBias` | 8,882 |
| `overObjects` | 7,372 |
| `drivability` | 4,226 |
| `gatedRoad` | 2,097 |
| `useTemplate` | 1,753 |
| `zBias` | 1,744 |
| `oneWay` | 1,001 |
| `endTangent` | 631 |
| `startTangent` | 619 |
| `lanesLeft` | 563 |
| `annotation` | 453 |
| `smoothness` | 382 |
| `lanesRight` | 366 |
| `name` | 304 |
| `useSubdivisions` | 294 |
| `autoJunction` | 236 |
| `autoLanes` | 203 |
| `internalName` | 141 |
| `flipDirection` | 107 |
| `hiddenInNavi` | 94 |
| `lanesInvert` | 93 |

### `TSStatic` fields

| Field | Objects |
| :--- | ---: |
| `class` | 81,964 |
| `__parent` | 81,964 |
| `shapeName` | 81,964 |
| `isRenderEnabled` | 81,840 |
| `position` | 81,478 |
| `rotationMatrix` | 72,114 |
| `persistentId` | 64,995 |
| `useInstanceRenderData` | 58,927 |
| `annotation` | 33,666 |
| `decalType` | 16,991 |
| `scale` | 11,766 |
| `instanceColor` | 7,348 |
| `child` | 6,282 |
| `nightEmissive` | 5,619 |
| `child11` | 4,317 |
| `collisionType` | 3,501 |
| `name` | 2,109 |
| `nightEmissiveColor` | 1,799 |
| `allowPlayerStep` | 513 |
| `hidden` | 396 |
| `forceDetail` | 170 |
| `allowPlayerStep0` | 72 |
| `dynamic` | 17 |
| `prebuildCollisionData` | 14 |
| `instanceColor1` | 13 |
| `signalInstance` | 11 |

### `GroundCover` fields

| Field | Objects |
| :--- | ---: |
| `name` | 229 |
| `class` | 229 |
| `__parent` | 229 |
| `Types` | 229 |
| `maxElements` | 229 |
| `radius` | 227 |
| `shapeCullRadius` | 225 |
| `shapesCastShadows` | 225 |
| `position` | 224 |
| `material` | 218 |
| `windTurbulenceFrequency` | 217 |
| `dissolveRadius` | 215 |
| `gridSize` | 213 |
| `maxBillboardTiltAngle` | 212 |
| `seed` | 208 |
| `windGustStrength` | 177 |
| `windGustLength` | 161 |
| `windTurbulenceStrength` | 145 |
| `windGustFrequency` | 144 |
| `persistentId` | 127 |
| `reflectScale` | 20 |
| `rotationMatrix` | 12 |
| `windDirection` | 8 |
| `hidden` | 6 |
| `zOffset` | 5 |
| `cloneOrigin` | 3 |
| `annotation` | 1 |

### `TimeOfDay` fields

| Field | Objects |
| :--- | ---: |
| `name` | 19 |
| `class` | 19 |
| `persistentId` | 19 |
| `__parent` | 19 |
| `position` | 19 |
| `play` | 19 |
| `startTime` | 19 |
| `time` | 19 |
| `axisTilt` | 18 |
| `animate` | 16 |
| `version` | 15 |
| `latitude` | 14 |
| `longitude` | 14 |
| `dstRule` | 13 |
| `utcOffset` | 13 |
| `animate0` | 11 |
| `azimuthOverride` | 9 |
| `enableStartTimeFallBack` | 9 |
| `rotationMatrix` | 5 |
| `day` | 4 |
| `dayLength` | 1 |

### `ScatterSky` fields

| Field | Objects |
| :--- | ---: |
| `name` | 19 |
| `class` | 19 |
| `persistentId` | 19 |
| `__parent` | 19 |
| `ambientScale` | 19 |
| `azimuth` | 19 |
| `colorize` | 19 |
| `elevation` | 19 |
| `flareScale` | 19 |
| `flareType` | 19 |
| `fogScale` | 19 |
| `mieScattering` | 19 |
| `moonAngularSize` | 19 |
| `moonLightColor` | 19 |
| `moonMat` | 19 |
| `moonScale` | 19 |
| `nightColor` | 19 |
| `nightCubemap` | 19 |
| `nightFogColor` | 19 |
| `shadowDarkenColor` | 19 |
| `skyBrightness` | 19 |
| `sunScale` | 19 |
| `position` | 18 |
| `occlusionScale` | 18 |
| `ambientScaleGradientFile` | 17 |
| `colorizeGradientFile` | 17 |
| `enableFogFallBack` | 17 |
| `fogScaleGradientFile` | 17 |
| `nightFogGradientFile` | 17 |
| `nightGradientFile` | 17 |
| `sunScaleGradientFile` | 17 |
| `moonAzimuth` | 16 |
| `moonElevation` | 16 |
| `constellationNames` | 15 |
| `meteorRate` | 15 |
| `moonIllumination` | 15 |
| `moonOrbitNodeRad` | 15 |
| `starLocalSiderealTime` | 15 |
| `starVisibility` | 15 |
| `starLatitude` | 14 |
| `moonEnabled` | 12 |
| `useNightCubemap` | 3 |
| `colorizeAmount` | 2 |
| `exposure` | 2 |
| `rayleighScattering` | 2 |
| `groundAlbedo` | 1 |
| `rotationMatrix` | 1 |
| `sunSize` | 1 |

### `SpawnSphere` fields

| Field | Objects |
| :--- | ---: |
| `class` | 103 |
| `__parent` | 103 |
| `dataBlock` | 103 |
| `name` | 101 |
| `radius` | 101 |
| `position` | 99 |
| `persistentId` | 97 |
| `sphereWeight` | 93 |
| `rotationMatrix` | 90 |
| `homingCount` | 82 |
| `indoorWeight` | 82 |
| `lockCount` | 82 |
| `outdoorWeight` | 82 |
| `enabled` | 76 |
| `isAIControlled` | 76 |
| `autoplaceOnSpawn` | 68 |

### `BeamNGWaypoint` fields

| Field | Objects |
| :--- | ---: |
| `class` | 1,476 |
| `__parent` | 1,476 |
| `position` | 1,476 |
| `scale` | 1,459 |
| `name` | 1,451 |
| `persistentId` | 1,417 |
| `rotationMatrix` | 696 |
| `cloneOrigin` | 300 |
| `excludeFromMap` | 24 |
| `internalName` | 7 |
| `drawDebug` | 7 |
| `directionalWaypoint` | 6 |

### `SFXEmitter` fields

| Field | Objects |
| :--- | ---: |
| `name` | 139 |
| `class` | 139 |
| `persistentId` | 139 |
| `__parent` | 139 |
| `position` | 139 |
| `fadeInTime` | 139 |
| `fadeOutTime` | 139 |
| `scale` | 139 |
| `isLooping` | 137 |
| `maxDistance` | 137 |
| `rotationMatrix` | 107 |
| `track` | 98 |
| `useTrackDescriptionOnly` | 98 |
| `cloneOrigin` | 64 |
| `referenceDistance` | 56 |
| `is3D` | 17 |
| `locked` | 4 |
| `volume` | 2 |

### `Forest` fields

| Field | Objects |
| :--- | ---: |
| `name` | 17 |
| `class` | 17 |
| `persistentId` | 17 |
| `__parent` | 17 |
| `lodReflectScalar` | 9 |
| `locked` | 1 |
| `annotation` | 1 |
| `mode` | 1 |
| `position` | 1 |
| `rotationMatrix` | 1 |

### `TerrainBlock` fields

| Field | Objects |
| :--- | ---: |
| `name` | 16 |
| `class` | 16 |
| `persistentId` | 16 |
| `__parent` | 16 |
| `position` | 16 |
| `terrainFile` | 16 |
| `materialTextureSet` | 15 |
| `maxHeight` | 15 |
| `baseTexSize` | 12 |
| `minimapImage` | 12 |
| `squareSize` | 4 |
| `annotation` | 1 |
| `screenError` | 1 |

### `LevelInfo` fields

| Field | Objects |
| :--- | ---: |
| `name` | 22 |
| `class` | 22 |
| `__parent` | 22 |
| `canvasClearColor` | 22 |
| `fogColor` | 22 |
| `persistentId` | 21 |
| `globalEnviromentMap` | 21 |
| `fogAtmosphereHeight` | 20 |
| `fogDensity` | 20 |
| `gravity` | 20 |
| `visibleDistance` | 20 |
| `enabled` | 17 |
| `temperatureCurveC` | 13 |
| `desc0` | 3 |
| `levelName` | 3 |
| `bigMapLevelBorderVisible` | 2 |
| `soundAmbience` | 1 |
| `nearClip` | 1 |
| `ambientLightBlendPhase` | 1 |

### `CloudLayer` fields

| Field | Objects |
| :--- | ---: |
| `name` | 22 |
| `class` | 22 |
| `__parent` | 22 |
| `Textures` | 22 |
| `texture` | 22 |
| `windSpeed` | 22 |
| `persistentId` | 21 |
| `position` | 21 |
| `baseColor` | 20 |
| `coverage` | 20 |
| `exposure` | 20 |
| `height` | 20 |
| `cloneOrigin` | 6 |
| `rotationMatrix` | 2 |
| `cirrusCoverage` | 1 |
| `cirrusDensity` | 1 |
| `altitudeKm` | 1 |

`DecalRoad` nodes have 4 values in all 257,233 nodes. No `MeshRoad` object occurs in the official levels of this version.

`TSStatic` `collisionType` is set on a minority of objects; the values that occur in level and prefab files are `Visible Mesh Final` and `None`.

### `TerrainMaterial` keys (`art/terrains/*materials.json`)

| Key | Materials |
| :--- | ---: |
| `internalName` | 191 |
| `class` | 191 |
| `persistentId` | 191 |
| `groundmodelName` | 191 |
| `aoBaseTex` | 189 |
| `aoDetailTex` | 189 |
| `aoMacroTex` | 189 |
| `baseColorBaseTex` | 189 |
| `baseColorDetailStrength` | 189 |
| `baseColorDetailTex` | 189 |
| `baseColorMacroStrength` | 189 |
| `baseColorMacroTex` | 189 |
| `heightBaseTex` | 189 |
| `heightDetailTex` | 189 |
| `heightMacroTex` | 189 |
| `normalBaseTex` | 189 |
| `normalDetailStrength` | 189 |
| `normalDetailTex` | 189 |
| `normalMacroTex` | 189 |
| `roughnessBaseTex` | 189 |
| `roughnessDetailTex` | 189 |
| `roughnessMacroTex` | 189 |
| `aoBaseTexSize` | 186 |
| `baseColorBaseTexSize` | 186 |
| `heightBaseTexSize` | 186 |
| `macroDistances` | 186 |
| `normalBaseTexSize` | 186 |
| `roughnessBaseTexSize` | 186 |
| `roughnessDetailStrength` | 186 |
| `normalMacroStrength` | 185 |
| `roughnessMacroStrength` | 185 |
| `aoMacroTexSize` | 143 |
| `baseColorMacroTexSize` | 143 |
| `heightMacroTexSize` | 143 |
| `normalMacroTexSize` | 143 |
| `roughnessMacroTexSize` | 143 |
| `annotation` | 130 |
| `detailDistances` | 102 |
| `name` | 99 |
| `detailSize` | 56 |
| `diffuseSize` | 56 |
| `macroStrength` | 56 |
| `detailStrength` | 54 |
| `macroDistance` | 54 |
| `macroSize` | 54 |
| `macroDistAtten` | 49 |
| `detailDistance` | 49 |
| `aoDetailTexSize` | 47 |
| `baseColorDetailTexSize` | 47 |
| `heightDetailTexSize` | 47 |

### `DecalData` keys (`managedDecalData.json`)

| Key | Entries |
| :--- | ---: |
| `name` | 114 |
| `class` | 114 |
| `material` | 114 |
| `textureCoordCount` | 112 |
| `persistentId` | 110 |
| `fadeEndPixelSize` | 102 |
| `size` | 96 |
| `fadeStartPixelSize` | 94 |
| `renderPriority` | 80 |
| `textureCoords` | 75 |
| `texCols` | 65 |
| `texRows` | 65 |
| `randomize` | 56 |
| `frame` | 48 |
| `order_simset` | 12 |
| `clippingAngle` | 4 |
| `annotation` | 1 |

### Forest instance keys (`*.forest4.json`, sampled)

| Key and type | Lines |
| :--- | ---: |
| `pos:list3` | 148,966 |
| `rotationMatrix:list9` | 148,966 |
| `type:str` | 148,966 |
| `ctxid:int` | 148,710 |
| `scale:float` | 126,938 |
| `scale:int` | 22,028 |

### `map.json`

11 levels have one. Top-level key: `segments`. Keys inside a segment:

| Key | Segments |
| :--- | ---: |
| `nodes` | 168 |
| `drivability` | 168 |
| `oneWay` | 68 |
| `flipDirection` | 43 |
| `lanesLeft` | 23 |
| `speedLimit` | 17 |
| `gatedRoad` | 15 |
| `lanesRight` | 4 |

### Level `info.json` keys

| Key | Levels |
| :--- | ---: |
| `defaultDate` | 21 |
| `title` | 21 |
| `description` | 21 |
| `previews` | 21 |
| `authors` | 21 |
| `size` | 19 |
| `biome` | 19 |
| `roads` | 19 |
| `defaultSpawnPointName` | 19 |
| `suitablefor` | 18 |
| `features` | 18 |
| `multiseat` | 15 |
| `spawnPoints` | 15 |
| `region` | 12 |
| `country` | 11 |
| `supportsTraffic` | 8 |
| `isAuxiliary` | 6 |
| `supportsTimeOfDay` | 6 |
| `roadRules` | 3 |
| `minimap` | 2 |
| `flowgraphs` | 2 |
| `disableQuickraceTimeOfDay` | 1 |
| `bigMapProperties` | 1 |
| `localUnits` | 1 |

`roadRules` keys: `turnOnRed` (2), `rightHandDrive` (1).

### Other level files

| File pattern | Files |
| :--- | ---: |
| `items.level.json` | 1,275 |
| `*.forest4.json` | 1,081 |
| `*.dae.asset.json` | 615 |
| `*.materials.json` | 495 |
| `*.prefab.json` | 146 |
| `*.json` | 136 |
| `*.boundary.json` | 65 |
| `*.path.json` | 64 |
| `*.race.json` | 57 |
| `*.startingposition.json` | 56 |
| `*.campath.json` | 37 |
| `*.sites.json` | 36 |
| `*.trail.json` | 36 |
| `info.json` | 35 |
| `*.audiosfx.json` | 26 |
| `main.decals.json` | 21 |
| `*.ter` | 19 |
| `*.facilities.json` | 19 |
| `manageditemdata.json` | 17 |
| `*.forestbrushes4.json` | 17 |
| `*.terrain.json` | 17 |
| `manageddecaldata.json` | 15 |
| `*.driftspot.json` | 14 |
| `map.json` | 11 |
| `*.vehgroup.json` | 7 |
| `*.forestbrushes.json` | 7 |
| `*.buslines.json` | 5 |
| `*.perfannotation.json` | 5 |
| `*.cs` | 4 |
| `*.forest.json` | 3 |

`*.sites.json` names: `bounds.sites.json` (14), `city.sites.json` (8), `facilities.sites.json` (6), `garages.sites.json` (1), `startinglines.sites.json` (1), `fuelstations.sites.json` (1), `mechanics.sites.json` (1), `mixed.sites.json` (1), `residential.sites.json` (1), `restaurants.sites.json` (1), `warehouses.sites.json` (1).

`signals.json` top-level keys: `controllers`, `instances`, `sequences`.
