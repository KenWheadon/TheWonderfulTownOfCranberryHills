class KM:
    """the kit's Mould behind the calls s7 uses"""
    H=1.98
    def __init__(s):s.m=bear.Mould()
    def at(s,M,sq=1.):
        s.m.show(M is not None)
        if M is not None:s.m.at(M=M@Matrix.Diagonal((sq,min(1,sq*1.05),1,1)))
    def top(s):return s.m.hole()
MD=KM()
