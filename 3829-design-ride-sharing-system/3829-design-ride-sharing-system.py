from collections import OrderedDict, deque

class RideSharingSystem:

    def __init__(self):
        self.riders = OrderedDict()
        self.drivers = deque()

    def addRider(self, riderId: int) -> None:
        self.riders[riderId] = None

    def addDriver(self, driverId: int) -> None:
        self.drivers.append(driverId)

    def matchDriverWithRider(self) -> list[int]:

        if not self.riders or not self.drivers:
            return [-1, -1]

        driver = self.drivers.popleft()
        rider, _ = self.riders.popitem(last=False)

        return [driver, rider]

    def cancelRider(self, riderId: int) -> None:
        self.riders.pop(riderId, None)