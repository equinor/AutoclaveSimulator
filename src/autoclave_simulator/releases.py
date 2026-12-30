"""Engine releases, newest first. The package build reads MODEL_VERSION."""

MODEL_VERSION = '2.10.0'
MODEL_LABEL = f'Model v{MODEL_VERSION}'
MODEL_HISTORY = (
    ('30 December 2026', MODEL_VERSION, 'Added optional CO and COS feeds with nonreacting CSTR transport, outlet tracking and elemental balances.'),
    ('19 December 2026', '2.9.0', 'Engine only: revised density and hydration effects on NO recycling and sulfur conversion. Web kinetics unchanged.'),
    ('19 December 2026', '2.8.0', 'Engine only: revised competition for cold, hydrated surface sites. Web kinetics unchanged.'),
    ('19 December 2026', '2.7.0', 'Engine only: revised cold-film chemistry and competition between sulfide and glycol. Web kinetics unchanged.'),
    ('19 December 2026', '2.6.0', 'Engine only: added mixed sulfide and NO₂ activation in dilute CO₂. Web kinetics unchanged.'),
    ('19 December 2026', '2.5.0', 'Engine only: added surface oxide accumulation. Web kinetics unchanged.'),
    ('18 December 2026', '2.4.0', 'Added an apparent wet-steel route from H₂S, NO₂ and O₂ to SO₂, NO and water, with SO₂ competition for NO oxidation.'),
    ('18 December 2026', '2.3.0', 'Added a retained ammonium bisulfate equivalent on carbon steel, competing for mobile and bound NO₂. Updated wet-film NO oxidation and recovery of unbound sulfate.'),
    ('18 December 2026', '2.2.1', 'Replaced the dense-phase water threshold for NO recycling with gradual wet-film competition between H₂S conversion and oxidative NO₂ uptake on carbon steel.'),
    ('18 December 2026', '2.2.0', 'Added finite NO₂ storage, sulfide reduction of bound NO₂ and competition for NO oxidation sites. Included optional H₂S analyser delay and disconnected feed setpoints during closed holds.'),
    ('18 December 2026', '2.1.1', 'Added competing NO-forming oxidation of methanol and glycol. Updated carbon-steel rinse recovery for oxidant exposure, cold films and salt retention.'),
    ('18 December 2026', '2.1.0', 'Added optional organic feeds, apparent NO₂ reactions and an impurity carbon balance for autoclave runs.'),
    ('18 December 2026', '2.0.1', 'Changed the default final phase duration to 100 hours. The duration remains editable.'),
    ('17 December 2026', '2.0.0', 'Updated carbon-steel oxygen uptake, nitrogen and sulfur reactions, and water retention in surface films. Added optional analyser response and rinse-ion recovery estimates.'),
    ('16 October 2026', '1.2.0', 'Set the reactive coupon area to zero for inert and stainless-steel selections.'),
    ('15 September 2026', '1.1.0', 'Integrated the reaction model with phase-by-phase mass balances, corrosion rates and wash-water chemistry.'),
    ('4 September 2026', '1.0.0', 'Introduced the stirred-tank simulator with configurable reactor geometry and time-dependent impurity feeds.'),
)
