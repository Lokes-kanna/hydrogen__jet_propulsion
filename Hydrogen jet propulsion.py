"""def compute_thrust(m_dot, v_exit):
    return(m_dot * v_exit)

m_dot = 711
v_exit = 280    
print(compute_thrust(m_dot,v_exit)

def fuel_flow(far,m_dot_air):
    m_dot_fuel=far*m_dot_air
    return(m_dot_fuel)
far=0.014
m_dot_air=17
print(fuel_flow(far,m_dot_air))

def tsfc(m_dot_fuel, thrust):
    
    ratio=m_dot_fuel/thrust
    return(ratio)
m_dot_fuel=0.24
thrust=17850


print(tsfc(m_dot_fuel,thrust))


# ----------------------------------------------
# Mass flow calculation
# ----------------------------------------------

def m_split(m_tot, bpr):

    m_core = m_tot / (bpr + 1)
    m_fan = bpr * m_core

    return m_fan, m_core


m_tot = 187
bpr = 10

m_fan, m_core = m_split(m_tot, bpr)

print("Mass flow fan:", m_fan)
print("Mass flow core:", m_core)


# ----------------------------------------------
# Thrust Calculation
# ----------------------------------------------

def thrust(m_fan, m_core, v_fan, v_core, v_af):

    fan_thrust = m_fan * (v_fan - v_af)
    core_thrust = m_core * (v_core - v_af)

    return fan_thrust + core_thrust


# ----------------------------------------------
# Fuel Flow Calculation
# ----------------------------------------------

def fuel_flow(far, m_core):

    m_dot_fuel = far * m_core
    return m_dot_fuel

far = 0.014
m_dot_fuel = fuel_flow(far, m_core)
# ----------------------------------------------
# TSFC Calculation
# ----------------------------------------------

def tsfc(m_dot_fuel, thrust_value):

    return m_dot_fuel / thrust_value


# ----------------------------------------------
# INPUT VALUES
# ----------------------------------------------

v_fan = 320
v_core = 600
v_af = 250
#far = 0.014


# ----------------------------------------------
# Calculations
# ----------------------------------------------

engine_thrust = thrust(m_fan, m_core, v_fan, v_core, v_af)

fuel = fuel_flow(far, m_core)

tsfc_value = tsfc(fuel, engine_thrust)


# ----------------------------------------------
# Output
# ----------------------------------------------

print("Thrust:", engine_thrust)
print("Fuel:", fuel)
print("TSFC value:", tsfc_value)

#-----------------------------------------------
#              Mission Fuel
#-----------------------------------------------

def mission_fuel(m_dot_fuel, time):
    fuel_tot = m_dot_fuel * time
    return(fuel_tot)

time = 7200 # assumed can be changed 

fuel_tot = mission_fuel(m_dot_fuel, time)
print(mission_fuel(m_dot_fuel, time))

#-------------------------------
#      Hydrogen energy Calculation
#-----------------------------------

def hydrogen_energy(fuel_mass, lhv):
    energy = fuel_mass * lhv
    return energy

lhv = 120e6

energy = (hydrogen_energy(fuel_tot, lhv))
print("hydrogen_energy:", energy)

#-------------------------------------
#        hydrogen tank
#-------------------------------------

def hydrogen_tank(fuel_mass):
    tank_mass = 0.3* fuel_mass
    return(tank_mass)

tank_mass = hydrogen_tank(fuel_tot)
print("hydrogen tank:",tank_mass)

def hydrogen_tank_volume(fuel_mass, density):
    volume = fuel_mass / density
    return(volume)

density = 71
volume = hydrogen_tank_volume(fuel_tot, density)

print("hydrogen volume:",volume)"""

# ----------------------------------------------
# Mass flow calculation
# ----------------------------------------------

def m_split(m_tot, bpr):
    m_core = m_tot / (bpr + 1)
    m_fan = bpr * m_core
    return m_fan, m_core

m_tot = 187       # Total mass flow (kg/s)
bpr = 10

m_fan, m_core = m_split(m_tot, bpr)

print("Mass flow fan:", m_fan)
print("Mass flow core:", m_core)

# ----------------------------------------------
# Thrust Calculation
# ----------------------------------------------

def thrust(m_fan, m_core, v_fan, v_core, v_af):
    fan_thrust = m_fan * (v_fan - v_af)
    core_thrust = m_core * (v_core - v_af)
    return fan_thrust + core_thrust

v_fan = 320
v_core = 600
v_af = 250

engine_thrust = thrust(m_fan, m_core, v_fan, v_core, v_af)
print("Thrust:", engine_thrust)

# ----------------------------------------------
# Fuel Flow Calculation
# ----------------------------------------------

def fuel_flow(far, m_core):
    m_dot_fuel = far * m_core
    return m_dot_fuel

far = 0.014
m_dot_fuel = fuel_flow(far, m_core)
print("Fuel flow rate:", m_dot_fuel)

# ----------------------------------------------
# TSFC Calculation
# ----------------------------------------------

def tsfc(m_dot_fuel, thrust_value):
    return m_dot_fuel / thrust_value

tsfc_value = tsfc(m_dot_fuel, engine_thrust)
print("TSFC value:", tsfc_value)

# ----------------------------------------------
# Mission Fuel Calculation
# ----------------------------------------------

def mission_fuel(m_dot_fuel, time):
    fuel_tot = m_dot_fuel * time
    return fuel_tot

time = 7200  # mission time in seconds
fuel_tot = mission_fuel(m_dot_fuel, time)
print("Total mission hydrogen (kg):", fuel_tot)

# ----------------------------------------------
# Hydrogen Energy Calculation
# ----------------------------------------------

def hydrogen_energy(fuel_mass, lhv):
    energy = fuel_mass * lhv
    return energy

lhv = 120e6  # J/kg
energy = hydrogen_energy(fuel_tot, lhv)
print("Hydrogen energy required (J):", energy)

# ----------------------------------------------
# Hydrogen Tank Mass
# ----------------------------------------------

def hydrogen_tank(fuel_mass):
    tank_mass = 0.3 * fuel_mass
    return tank_mass

tank_mass = hydrogen_tank(fuel_tot)
print("Hydrogen tank mass (kg):", tank_mass)

# ----------------------------------------------
# Hydrogen Tank Volume
# ----------------------------------------------

def hydrogen_tank_volume(fuel_mass, density):
    volume = fuel_mass / density
    return volume

density = 71  # kg/m³ for LH2
volume = hydrogen_tank_volume(fuel_tot, density)
print("Hydrogen tank volume (m³):", volume)

# ----------------------------------------------
# Aircraft CG Calculation (Conceptual)
# ----------------------------------------------

def aircraft_cg(masses, positions):
    total_mass = sum(masses)
    cg = sum([m * p for m, p in zip(masses, positions)]) / total_mass
    return cg

# Assumed component masses and positions
masses = [8000, 2000, tank_mass]     # fuselage+payload, engines, hydrogen tank
positions = [10, 5, 15]              # corresponding longitudinal positions (m from nose)

cg_location = aircraft_cg(masses, positions)
print("Approximate aircraft CG location (m from nose):", cg_location)


