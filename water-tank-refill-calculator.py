# Day 69 - 2026-12-14 - Water Tank Refill Calculator
# Repo: 2026-12-14-water-tank-refill-calculator
# What it does: bashar pani-r tank koto litre, ekhon koto % bhora ache,
# ar pump proti minute e koto litre pani tole - egula dile tank full
# korte koto minute pump chalate hobe hisab kore dey. Protidin koto
# litre pani lage seta dile full tank koy din jabe setao bole dey.
# Useful for: pump chaliye bhule giye tank overflow kora erate, ar
# pani na thakle full tank diye koy din cholbe seta age theke jante.
#
# Usage:
#   python3 water-tank-refill-calculator.py --tank 1000 --level 25 --flow 20
#       -> 1000 litre tank, 25% bhora, pump 20 litre/minute
#   python3 water-tank-refill-calculator.py --tank 2000 --level 0 --flow 25 --daily 400
#       -> full korte somoy + full tank koy din jabe
#   python3 water-tank-refill-calculator.py --test
#   python3 water-tank-refill-calculator.py   (interactive)

import sys


def refill(tank_litres, level_percent, flow_per_minute):
    """Tank full korte koto litre pani ar koto minute lagbe."""
    if tank_litres <= 0:
        raise ValueError("tank er size 0 er beshi hote hobe")
    if not 0 <= level_percent <= 100:
        raise ValueError("level 0 theke 100% er moddhe hote hobe")
    if flow_per_minute <= 0:
        raise ValueError("pump er flow 0 er beshi hote hobe")
    current = tank_litres * level_percent / 100
    needed = tank_litres - current
    minutes = needed / flow_per_minute
    return current, needed, minutes


def days_of_water(litres, daily_use):
    """Koto litre pani diye protidin er khoroch e koy din cholbe."""
    if daily_use <= 0:
        raise ValueError("protidin er khoroch 0 er beshi hote hobe")
    return litres / daily_use


def show(tank, level, flow, daily=None):
    current, needed, minutes = refill(tank, level, flow)
    print(f"Tank: {tank:g} litre, ekhon ache {current:.0f} litre ({level:g}%)")
    if needed == 0:
        print("Tank already full - pump chalanor dorkar nai.")
    else:
        hours = int(minutes // 60)
        rest = minutes - hours * 60
        time_text = f"{hours} ghonta {rest:.0f} minute" if hours else f"{minutes:.0f} minute"
        print(f"Full korte lagbe: {needed:.0f} litre pani")
        print(f"Pump chalate hobe: motamuti {time_text} ({flow:g} litre/minute hishebe)")
        print("Tip: oi somoy por pump bondho korte mone rakho, nahole pani overflow hobe.")
    if daily:
        print(f"Full tank ({tank:g} litre) diye protidin {daily:g} litre khoroch e "
              f"motamuti {days_of_water(tank, daily):.1f} din cholbe.")


def run_test():
    current, needed, minutes = refill(1000, 25, 20)
    assert current == 250 and needed == 750 and minutes == 37.5
    current, needed, minutes = refill(2000, 0, 25)
    assert current == 0 and needed == 2000 and minutes == 80
    _, needed, minutes = refill(500, 100, 10)
    assert needed == 0 and minutes == 0
    assert days_of_water(2000, 400) == 5
    for bad in (lambda: refill(0, 50, 10),
                lambda: refill(1000, 101, 10),
                lambda: refill(1000, -1, 10),
                lambda: refill(1000, 50, 0),
                lambda: days_of_water(1000, 0)):
        try:
            bad()
            raise AssertionError("bhul input e error asha uchit chilo")
        except ValueError:
            pass
    print("Sob test pass")


def main(argv):
    if "--test" in argv:
        run_test()
        return
    tank = level = flow = daily = None
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--tank":
            tank = float(argv[i + 1]); i += 2
        elif arg == "--level":
            level = float(argv[i + 1]); i += 2
        elif arg == "--flow":
            flow = float(argv[i + 1]); i += 2
        elif arg == "--daily":
            daily = float(argv[i + 1]); i += 2
        else:
            print(f"Unknown option: {arg}")
            return
    if tank is None:
        tank = float(input("Tank koto litre? "))
    if level is None:
        level = float(input("Ekhon koto % bhora ache? "))
    if flow is None:
        flow = float(input("Pump proti minute e koto litre tole? "))
    show(tank, level, flow, daily)


if __name__ == "__main__":
    main(sys.argv[1:])
