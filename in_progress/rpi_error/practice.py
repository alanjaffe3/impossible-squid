import pyvisa

rm = pyvisa.ResourceManager()
name = "USB0::0x0957::0x0A07::MY53200001::INSTR"

class PowerSupply:
    def __init__(self, value):
        self.value = value


class AgilentPSU(PowerSupply):
    def __init__(self, name):
        super().__init__(name)
        try:
            rm = pyvisa.ResourceManager()
            self.inst = rm.open_resource(name)

            print(self.inst.query("*IDN?"))
        except Exception as e:            print(f"Error connecting to instrument: {e}")

class SimulationPSU(PowerSupply):
    def __init__(self, value):
        super().__init__(value)




import pyvisa
import random

class PowerSupply:
    """
    Base class acting as a 'Contract' for all Power Supplies.
    This ensures all PSU objects have the same methods and attributes.
    """
    def __init__(self, resource_id):
        self.resource_id = resource_id
        self._voltage = 0.0
        self._is_output_enabled = False

    def set_voltage(self, voltage):
        """Placeholder: Subclasses must override this to talk to hardware."""
        raise NotImplementedError("Subclasses must implement set_voltage()")

    def get_current(self):
        """Placeholder: Subclasses must override this to read from hardware."""
        raise NotImplementedError("Subclasses must implement get_current()")

    def __repr__(self):
        return f"<{self.__class__.__name__} ID: {self.resource_id}>"


class AgilentPSU(PowerSupply):
    """Implementation for physical Agilent/Keysight hardware via SCPI."""
    def __init__(self, resource_id):
        # Pass the ID up to the parent
        super().__init__(resource_id)
        
        # Hardware-specific setup
        self.rm = pyvisa.ResourceManager()
        # In a real script, you'd wrap this in try/except for connection errors
        self.inst = self.rm.open_resource(self.resource_id)
        print(f"Connected to: {self.inst.query('*IDN?').strip()}")

    def set_voltage(self, voltage):
        self._voltage = voltage
        self.inst.write(f"VOLT {voltage}")
        print(f"Hardware Command: VOLT {voltage} sent to {self.resource_id}")

    def get_current(self):
        # Querying the actual hardware for a measurement
        result = self.inst.query("MEAS:CURR?")
        return float(result)


class SimulationPSU(PowerSupply):
    """Implementation for testing code without physical hardware."""
    def __init__(self, resource_id="SIM_01"):
        # We can provide a default ID for simulations
        super().__init__(resource_id)
        print(f"Simulation Mode: Power Supply {self.resource_id} initialized.")

    def set_voltage(self, voltage):
        self._voltage = voltage
        print(f"Simulating: Voltage adjusted to {voltage}V")

    def get_current(self):
        # Simulating Ohm's law: I = V/R. Assuming R is 15 Ohms.
        # Adding a bit of noise to make it look like real data
        noise = random.uniform(-0.02, 0.02)
        simulated_current = (self._voltage / 15.0) + noise
        return round(simulated_current, 4)

# --- EXAMPLE USAGE ---
if __name__ == "__main__":
    # In an interview, you'd show how easy it is to swap them:
    
    # psu = AgilentPSU("USB0::0x0957::0x0A07::MY53200001::INSTR")
    psu = SimulationPSU() 

    psu.set_voltage(12.0)
    print(f"Current Reading: {psu.get_current()} A")