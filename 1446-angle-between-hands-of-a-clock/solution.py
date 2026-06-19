class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        min_ang=minutes*6
        hour_ang=(hour%12)*30+0.5*minutes
        diff=abs(hour_ang-min_ang)
        return min(diff,360-diff)
