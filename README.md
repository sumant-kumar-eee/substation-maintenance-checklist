# Substation Maintenance Checklist

Practical maintenance checklists for electrical substations, by **Sumant Kumar**, Electrical Engineer. Based on substation operations and maintenance exposure during my training/internship experience associated with **PGCIL** (Power Grid Corporation of India Limited) substation practices, and my work in electrical maintenance and facility operations.

> Safety first: Always follow your organisation's safety rules, permit-to-work system, and switching procedures. This checklist is a general guide and does not replace site-specific instructions or manufacturer manuals.

## Daily Checks

- [ ] Record hourly readings: voltage, current, MW/MVAR, frequency, power factor
- [ ] Transformer: oil level in conservator, oil/winding temperature, cooling fans/pumps running, no abnormal sound or leakage
- [ ] Circuit breakers: SF6 gas pressure / vacuum status, spring charged indication, operation counter
- [ ] Battery bank and charger: DC voltage, charger healthy, no alarm
- [ ] Control room: relay flags/alarms checked and logged, SCADA communication healthy
- [ ] Yard inspection: no oil leakage, no bird nests on structures, earthing connections intact
- [ ] Fire fighting equipment available and accessible

## Weekly Checks

- [ ] Transformer breather: silica gel colour (replace/reactivate if pink)
- [ ] Battery: electrolyte level, specific gravity of pilot cells, terminal corrosion
- [ ] DG set (if available): fuel level, coolant, auto-start trial
- [ ] Air conditioning in control/relay room working
- [ ] Yard lighting and fencing condition
- [ ] Capacitor bank: fuses, unbalance relay, swelling of capacitor units

## Monthly Checks

- [ ] Transformer oil level, Buchholz relay gas check, OLTC operation counter and oil level
- [ ] Circuit breaker mechanism: lubrication points, heater supply, anti-condensation heaters
- [ ] Isolators and earth switches: alignment, contact condition, operating mechanism
- [ ] CT/PT: oil level (oil-filled types), terminal box condition, no leakage
- [ ] Lightning arresters: leakage current counter reading
- [ ] Earth pits: watering, visual condition of connections
- [ ] Relay panel: dust cleaning, terminal tightness (with permit), auxiliary supply voltage

## Quarterly / Half-Yearly Checks

- [ ] Thermography (hot-spot) survey of busbars, clamps, breaker terminals, transformer bushings
- [ ] Transformer oil sample for DGA (dissolved gas analysis) as per schedule
- [ ] Battery discharge / capacity test planning
- [ ] Breaker timing and contact resistance tests (during planned shutdown)
- [ ] Protection relay testing: secondary injection, trip circuit supervision
- [ ] Earth resistance measurement of station earth grid and individual pits

## Annual Maintenance (Planned Shutdown)

- [ ] Transformer: insulation resistance (IR) and polarisation index, tan-delta of bushings, oil BDV test, radiator cleaning, gasket replacement where needed
- [ ] Circuit breakers: contact resistance, timing test, SF6 moisture/dew point (GIS/AIS as applicable), mechanism overhaul as per OEM
- [ ] CT/PT testing: ratio, polarity, knee-point (protection CTs), IR value
- [ ] Relay calibration and end-to-end trip testing
- [ ] Busbar and jumper tightening, replacement of corroded hardware
- [ ] Complete earthing system testing and record updating
- [ ] Fire protection system testing (hydrant, extinguishers, alarm)

## Records to Maintain

- Log book (hourly readings, switching operations, tripping details)
- Transformer history card and oil test reports
- Breaker operation counter and maintenance history
- Battery log book
- Earth resistance test records
- Relay setting records (approved settings only)
- Permit-to-work and shutdown records

## Included Tool

`maintenance_schedule.py` — a small Python helper that prints the checklist for a chosen frequency (daily/weekly/monthly/annual) so it can be copied into a shift log or printed for the control room.

```bash
python maintenance_schedule.py
```

## About the Author

**Sumant Kumar** — Electrical Engineer, Bihar, India. Interests: substation operations and maintenance, power systems, solar energy, and facility operations. See also my [Electrical Maintenance Toolkit](https://github.com/sumant-kumar-eee/electrical-maintenance-toolkit) and [Solar Power Plant Monitoring](https://github.com/sumant-kumar-eee/solar-power-plant-monitoring).

- GitHub: https://github.com/sumant-kumar-eee
- LinkedIn: https://www.linkedin.com/in/sumant-kumar-8698633a0/

## License

Open source under the [MIT License](LICENSE). Suggestions from fellow substation engineers are welcome — please open an issue or pull request.
