# Sourced infeed conductor proposal

Project Intake records the **upstream breaker rating**, **expected running/load current**, **available fault current** and **one-way breaker-to-machine-disconnect/control-panel routed length in feet** as separate facts. The wire-status field does not derive one from another. If required facts or rule data are absent, it reports **Unresolved**. The user can still save a draft project.

A selected rule file is JSON with a top-level `infeed` object. It is a project-specific engineering input, not a bundled NFPA 79 or UL 508A table. Supply its values from a licensed, applicable source and check the installation conditions before using a candidate. The file must be smaller than 2 MB.

```json
{
  "infeed": {
    "profile": "project-specific reviewed method",
    "source": {"document": "source title", "revision": "source revision", "locator": "table/section"},
    "material": "reviewed conductor material",
    "insulation": "reviewed insulation/rating",
    "installation_method": "reviewed wiring method",
    "termination_temperature_c": 75,
    "ambient_c": 30,
    "current_carrying_conductors": 3,
    "condition_basis": {
      "ambient_c": 30,
      "current_carrying_conductors": 3,
      "termination_temperature_c": 75,
      "source": {"document": "condition source title", "revision": "revision", "locator": "conditions/derating section"}
    },
    "required_current_factor": 1.0,
    "breaker_ampacity_factor": 1.0,
    "voltage_drop_multiplier": 1.732,
    "max_drop_percent": 3.0,
    "correction_factors": [],
    "environment_reviewed": false,
    "hazardous_location_reviewed": false,
    "hazardous_location_classification": "",
    "ampacity_table": [
      {
        "size": "1/0",
        "size_unit": "AWG",
        "ampacity_a": 1,
        "resistance_ohm_km": 1,
        "source": {"document": "source title", "revision": "source revision", "locator": "specific row"}
      }
    ]
  }
}
```

**The numbers above only illustrate the JSON fields. They are deliberately unsuitable for design.** Do not use this example as a real rule file. Table entries must contain actual source-backed ampacity and resistance values in the stated units and be ordered by the designer's selection preference; the helper returns the first entry that passes. AWG accepts 1–40 and 1/0–4/0; metric entries use a positive area in mm². The `condition_basis` must carry a source and repeat the ambient, current-carrying conductor count and termination temperature used in the rule, so the cited table can be checked against the actual conditions. `correction_factors` are explicit factors in `(0, 1]`; use an empty array only when unity is justified. Set `environment_reviewed` to `true` after documenting harsh-environment effects when that request is checked. Classified-location requests additionally require a nonempty classification field in Project Intake, `hazardous_location_reviewed: true` in the rule, and an exactly matching `hazardous_location_classification` in the rule. This records a review gate; it does not certify a hazardous installation. The selected method must match material, insulation, termination rating, ambient, conductor count, routing and load duty.

The helper checks corrected ampacity against the greater of `load current × required_current_factor` and `breaker rating × breaker_ampacity_factor`. Its voltage-drop estimate uses supplied resistance and `voltage_drop_multiplier` over the entered one-way length. It does not calculate reactance, short-circuit withstand, protective coordination, SCCR, grounding, hazardous-location suitability or safety-system performance. The result status is **needs engineering decision**, never a construction release. The designer must verify the source, method, applicable edition, actual load and site conditions, and record an independent approval in the project process.
