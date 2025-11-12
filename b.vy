# @pragma version 0.4.0
# @license MIT

ToF : bool 
@deploy
def __init__():
    self.ToF = True

@external
def setbool(_ToF: bool):
    self.ToF = _ToF

@view
@external
def getbool() -> bool:
    return self.ToF