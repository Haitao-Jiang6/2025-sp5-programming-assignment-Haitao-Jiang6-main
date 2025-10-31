class task:
    def __init__(self,name,description,load,memory_required):
        self.__name = name
        self.__description = description
        self.__load = load
        self.__memory_required = memory_required
    
    def get_name(self):
        return self.__name
    def get_description(self):
        return self.__description
    def get_load(self):
        return self.__load
    def get_memory_required(self):
        return self.__memory_required
    
    name = property(get_name)
    description = property(get_description)
    load = property(get_load)
    memory_required = property(get_memory_required)

    
