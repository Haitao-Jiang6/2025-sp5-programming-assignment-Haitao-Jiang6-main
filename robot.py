"""
File: robot.py
Description: <A brief description of this Python module.>
Author: Haitao Jiang
ID: <student_id>
Student Username: <username>
GitHub Classroom Username: <username>
This is my own work as defined by the University's Academic Misconduct Policy.
"""

# TODO: Replace the <> and anything within them with the correct information.
class Robot:
    def __init__(self,model,tier,battery,low_power_mode,memory,temperature):
        self.__model = model
        self.__tier = tier
        self.__performance = 5
        self.__battery = battery
        self.__low_power_mode = low_power_mode
        self.__memory = memory
        self.__temperature = temperature
        self.__upgrades = []
        self.__task_log = []
    
    def get_model(self):
        return self.__model
    
    def get_tier(self):
        return self.__tier
    
    def get_performace(self):
        return self.__performance
    
    def get_battery(self):
        return self.__battery
    
    def get_low_power_mode(self):
        return self.__low_power_mode
    
    def get_memory(self):
        return self.__memory
    
    def get_temperature(self):
        return self.__temperature
    
    def get_upgrades(self):
        return self.__upgrades
    
    def get_task_log(self):
        return self.__task_log
    
    model = property(get_model)
    tier = property(get_tier)
    performance = property(get_performace)
    battery = property(get_battery)
    low_power_mode = property(get_low_power_mode)
    memory = property(get_memory)
    temperature = property(get_temperature)
    upgrades = property(get_upgrades)
    task_log = property(get_task_log)
    