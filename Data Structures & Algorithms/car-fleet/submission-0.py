class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        n = len(position)
        fleets = n

        for i in range(n):
            cars.append((position[i], speed[i]))
        
        cars.sort(key=lambda r: -r[0])

        times = []

        for pos, spd in cars:
            time = (target - pos) / spd
            if not times:
                times.append(time)
            else:
                if time <= times[-1]:
                    # this car forms a fleet with a car in front of it
                    continue
                else:
                    times.append(time)

        return len(times)