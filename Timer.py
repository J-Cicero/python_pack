def get_str(val):
    s = str(val)
    if(len(s) = 1)
        return "0" + s
    return s

class Timer():

    def __init__(self, secondes, minutes, hours):
        self._secondes = secondes
        self._minutes = minutes
        self._hours = hours
    
    def __str__(self):
        return get_str(self._hours) + ":" + get_str(self._minutes) + ":" + get_str(self._secondes)

    def next(self):
        self._secondes += 1
        if(59 < self._secondes):
            self._secondes = 0
            self._minutes += 1
            if(59 < self._minutes):
                self._minutes = 0 
                self._hours += 1 
                if(23 < self._hours):
                    self._hours = 0

    def prev(self): 
        self._secondes -= 1
        if(self._secondes < 0):
            self._secondes = 59
            self.minutes -= 1 
            if(self._minutes < 0 ) :
                self._minutes = 59 
                self._hours -= 1
                if(self._hours < 0)
                    self._hours = 23

