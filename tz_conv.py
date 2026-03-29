import argparse, datetime

OFFSETS = {
    "UTC": 0, "GMT": 0, "EST": -5, "EDT": -4, "CST": -6, "CDT": -5,
    "MST": -7, "MDT": -6, "PST": -8, "PDT": -7, "CET": 1, "CEST": 2,
    "JST": 9, "KST": 9, "IST": 5.5, "AEST": 10, "AEDT": 11,
    "NZST": 12, "NZDT": 13, "HST": -10, "AKST": -9, "AST": -4,
}

def convert(time_str, from_tz, to_tz):
    h, m = map(int, time_str.split(":"))
    off_from = OFFSETS.get(from_tz.upper(), 0)
    off_to = OFFSETS.get(to_tz.upper(), 0)
    utc_min = h * 60 + m - int(off_from * 60)
    dest_min = utc_min + int(off_to * 60)
    dest_h = (dest_min // 60) % 24
    dest_m = dest_min % 60
    day_off = dest_min // (24 * 60) - (0 if dest_min >= 0 else 1)
    day_str = "" if day_off == 0 else f" (+{day_off}d)" if day_off > 0 else f" ({day_off}d)"
    return f"{dest_h:02d}:{dest_m:02d} {to_tz.upper()}{day_str}"

def main():
    p = argparse.ArgumentParser(description="Timezone converter")
    p.add_argument("time", help="HH:MM")
    p.add_argument("from_tz")
    p.add_argument("to_tz", nargs="?")
    p.add_argument("--all", action="store_true")
    args = p.parse_args()
    if args.all:
        for tz in sorted(OFFSETS):
            print(convert(args.time, args.from_tz, tz))
    elif args.to_tz:
        print(convert(args.time, args.from_tz, args.to_tz))
    else:
        p.print_help()

if __name__ == "__main__":
    main()
