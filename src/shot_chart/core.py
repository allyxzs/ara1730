"""Basketball shot-chart core (pure, testable, offline)."""

DEMO = {"rimMade": 8, "rimAtt": 11, "paintMade": 5, "paintAtt": 9, "midMade": 4, "midAtt": 10,
        "cornerMade": 3, "cornerAtt": 5, "arcMade": 6, "arcAtt": 16, "ftMade": 7, "ftAtt": 9}

ZONES = [("rim", "Rim", 2), ("paint", "Paint (non-rim)", 2), ("mid", "Midrange", 2),
         ("corner", "Corner three", 3), ("arc", "Arc three", 3), ("ft", "Free throws", 1)]


def _count(data, key):
    v = data.get(key)
    if isinstance(v, bool) or not isinstance(v, (int, float)) or int(v) != v or v < 0:
        raise ValueError(f"{key} must be a non-negative integer")
    return int(v)


def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    zones, warnings = [], []
    total_att = total_made = total_points = 0
    fg_att = fg_made = threes_made = 0
    for key, label, value in ZONES:
        made, att = _count(data, key + "Made"), _count(data, key + "Att")
        if made > att:
            raise ValueError(f"{key}Made cannot exceed {key}Att")
        fg_pct = round(100 * made / att, 1) if att else 0.0
        pps = round(value * made / att, 3) if att else 0.0
        zones.append({"zone": key, "label": label, "made": made, "attempts": att,
                      "fgPct": fg_pct, "pointsPerShot": pps, "points": made * value})
        if 0 < att < 5:
            warnings.append(f"{label}: only {att} attempts — treat the percentage as a hint, not a verdict.")
        total_att += att
        total_made += made
        total_points += made * value
        if key != "ft":
            fg_att += att
            fg_made += made
        if value == 3:
            threes_made += made
    if fg_att == 0:
        raise ValueError("at least one field-goal attempt is required")
    for z in zones:
        z["dietSharePct"] = round(100 * z["attempts"] / total_att, 1) if total_att else 0.0
    field_zones = [z for z in zones if z["zone"] != "ft" and z["attempts"] > 0]
    best = max(field_zones, key=lambda z: z["pointsPerShot"])
    coldest = min(field_zones, key=lambda z: z["pointsPerShot"])
    efg = round(100 * (fg_made + 0.5 * threes_made) / fg_att, 1)
    ts_den = 2 * (fg_att + 0.44 * zones[-1]["attempts"])
    true_shooting = round(100 * total_points / ts_den, 1) if ts_den else 0.0
    return {
        "effectiveFgPct": efg,
        "fieldGoalPct": round(100 * fg_made / fg_att, 1),
        "trueShootingPct": true_shooting,
        "totalPoints": total_points, "fieldGoalAttempts": fg_att, "totalAttempts": total_att,
        "pointsPerShot": round(total_points / total_att, 3) if total_att else 0.0,
        "bestZone": best["label"], "coldestZone": coldest["label"],
        "zones": zones, "warnings": warnings,
        "recommendations": [
            f"Feed the {best['label'].lower()} ({best['pointsPerShot']} pts/shot) until the defense adjusts.",
            f"Cut or upgrade {coldest['label'].lower()} looks ({coldest['pointsPerShot']} pts/shot): drive, pass or step behind the line.",
            "Chart at least 30 attempts per zone before changing your shot diet for good.",
        ],
    }


def chart_bars():
    r = analyze(DEMO)
    return [(z["label"], z["fgPct"]) for z in r["zones"]]
