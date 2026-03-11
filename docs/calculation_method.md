# Hydrogen Aircraft Calculation Method

## 1. Mass Flow Split

The total mass flow is divided between the fan and the core using the bypass ratio.

m_core = m_tot / (BPR + 1)

m_fan = BPR × m_core


## 2. Thrust Calculation

The thrust is calculated using the momentum equation.

T = m_fan (v_fan − v_aircraft) + m_core (v_core − v_aircraft)


## 3. Fuel Flow

Fuel flow is determined from the fuel–air ratio.

m_fuel = FAR × m_core


## 4. TSFC

TSFC = m_fuel / Thrust


## 5. Mission Hydrogen Fuel

Total fuel required for the mission:

fuel_total = m_fuel × mission_time


## 6. Hydrogen Energy

Energy = fuel_mass × LHV


## 7. Hydrogen Tank Mass

Tank structural mass is assumed as 30% of the fuel mass.

tank_mass = 0.3 × fuel_mass


## 8. Hydrogen Tank Volume

Tank volume is calculated using liquid hydrogen density.

volume = fuel_mass / density


## 9. Aircraft Center of Gravity

The CG is calculated using:

x_CG = Σ(m_i × x_i) / Σ(m_i)
