def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    avg_speed = 0
    time = 0
    for speed in speeds:
        time += 60/speed
    return (60*len(speeds))/time
    