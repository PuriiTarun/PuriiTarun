"""Regenerate the globe in assets/header.svg with Python 3.10+ (standard library only).

Land polygons: Natural Earth 1:110m Land, v5.1.2 (public domain).
https://github.com/nvkelso/natural-earth-vector/blob/v5.1.2/geojson/ne_110m_land.geojson
Use --output PATH to generate into a separate file.
"""
import argparse
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RADIUS = 119
PERIOD = 24
ROTATION_STEPS = 72
ROUTE_STEPS = 96
PACKET_STEPS = 576
CHROME_ORIGIN = '<g transform="translate(739 162)">'
START = '<!-- BEGIN GENERATED GLOBE -->'
END = '<!-- END GENERATED GLOBE -->'
CITIES = {
    "Edmonton": (53.5461, -113.4938), "Vancouver": (49.2827, -123.1207),
    "Toronto": (43.6532, -79.3832), "New York": (40.7128, -74.0060),
    "London": (51.5072, -0.1276), "Frankfurt": (50.1109, 8.6821),
    "Dubai": (25.2048, 55.2708), "Singapore": (1.3521, 103.8198),
    "Tokyo": (35.6762, 139.6503), "Sydney": (-33.8688, 151.2093),
    "São Paulo": (-23.5505, -46.6333),
}
LINKS = [
    ("Vancouver", "Edmonton"), ("Edmonton", "Toronto"), ("Edmonton", "Tokyo"),
    ("Toronto", "New York"), ("New York", "London"), ("New York", "São Paulo"),
    ("London", "Frankfurt"), ("Frankfurt", "Dubai"), ("Dubai", "Singapore"),
    ("Singapore", "Tokyo"), ("Singapore", "Sydney"),
]


def geographic(latitude, longitude):
    lat, lon = map(math.radians, (latitude, longitude))
    return math.cos(lat) * math.sin(lon), math.sin(lat), math.cos(lat) * math.cos(lon)


def camera(angle):
    """Return the orthographic basis for this longitude, latitude and roll."""
    spin = math.radians(-95) + angle
    cs, ss = math.cos(spin), math.sin(spin)
    cp, sp = math.cos(math.radians(15)), math.sin(math.radians(15))
    cr, sr = math.cos(math.radians(-12)), math.sin(math.radians(-12))

    def project(point):
        x, y, z = point
        east, meridian = cs * x - ss * z, ss * x + cs * z
        north = cp * y - sp * meridian
        return cr * east - sr * north, sr * east + cr * north, sp * y + cp * meridian

    return project


def inside_ring(lon, lat, ring):
    inside = False
    previous_lon, previous_lat = ring[-1]
    for next_lon, next_lat in ring:
        if (next_lat > lat) != (previous_lat > lat):
            crossing = next_lon + (lat - next_lat) * (previous_lon - next_lon) / (previous_lat - next_lat)
            if lon < crossing:
                inside = not inside
        previous_lon, previous_lat = next_lon, next_lat
    return inside


def land_points(filename):
    polygons = []
    for feature in json.loads(filename.read_text(encoding="utf-8"))["features"]:
        geometry = feature["geometry"]
        rings = geometry["coordinates"]
        for polygon in (rings if geometry["type"] == "MultiPolygon" else [rings]):
            lons, lats = zip(*polygon[0])
            polygons.append((min(lons), max(lons), min(lats), max(lats), polygon))
    points = []
    for row, lat in enumerate(range(-87, 90, 3)):
        # Keep a fixed meridian lattice and thin high latitudes to counter
        # convergence. Offset successive rings' selection with an irrational phase.
        density = math.cos(math.radians(lat))
        for column in range(120):
            if (column * density + row * 0.618034) % 1 >= density:
                continue
            lon = -180 + (column + 0.25) * 3
            if any(w <= lon <= e and south <= lat <= north and inside_ring(lon, lat, rings[0])
                   and not any(inside_ring(lon, lat, hole) for hole in rings[1:])
                   for w, e, south, north, rings in polygons):
                points.append((lat, lon))
    return points


class Route:
    def __init__(self, start, end):
        self.start, self.end = start, end
        self.angle = math.acos(sum(a * b for a, b in zip(start, end)))
        self.lift = min(0.083, self.angle * 0.095)

    def at(self, fraction):
        denominator = math.sin(self.angle)
        a = math.sin((1 - fraction) * self.angle) / denominator
        b = math.sin(fraction * self.angle) / denominator
        radius = 1 + self.lift * math.sin(math.pi * fraction)
        return tuple(radius * (a * x + b * y) for x, y in zip(self.start, self.end))


def packet_state(time, index):
    cycle = PERIOD / (3, 4, 4, 6, 3, 4, 6, 4, 4, 6, 4)[index]
    phase = (time / cycle + index * 0.381966) % 1
    fraction = min(1, phase / 0.82)
    fade = max(0, min(1, fraction / 0.12, (1 - fraction) / 0.17))
    return fraction, fade * fade * (3 - 2 * fade)


def opacity(value):
    return round(max(0, min(1, value)), 2)


def xy(point):
    return round(RADIUS * point[0], 1), round(-RADIUS * point[1], 1)


def sample_projections(count):
    return [camera(math.tau * step / count) for step in range(count)]


def animation(attribute, values, transform=None):
    attributes = f'attributeName="{attribute}"'
    tag = "animate"
    if transform:
        tag = "animateTransform"
        attributes += f' type="{transform}"'
    loop = ";".join(str(value) for value in [*values, values[0]])
    return f'<{tag} {attributes} values="{loop}" dur="{PERIOD}s" repeatCount="indefinite"/>'


def meridian_pose(longitude, spin):
    offset = math.radians(longitude + 95) - spin
    tilt = math.radians(15)
    scale = math.sin(offset)
    slope = math.sin(tilt) * math.cos(offset)
    clip_angle = math.degrees(math.atan2(-math.sin(tilt), math.cos(tilt) * math.cos(offset)))
    return round(scale, 5), round(math.degrees(math.atan(slope)), 4), round(clip_angle, 4)


def land_markup(land):
    # In meridian-local coordinates, u=R*cos(latitude) and v=-R*sin(latitude).
    # Longitude rotation projects the entire meridian with scaleX and skewY.
    # A local half-plane clips negative depth before the projection is applied.
    nodes = {}
    for latitude, longitude in land:
        lat = math.radians(latitude)
        u, v = RADIUS * math.cos(lat), -RADIUS * math.sin(lat)
        nodes.setdefault(longitude, []).append(f"M{u:.2f},{v:.2f}h.03")

    moving, still = [], []
    count = 96
    for index, (longitude, markers) in enumerate(sorted(nodes.items())):
        scales, skews, clips = zip(*(meridian_pose(longitude, math.tau * step / count)
                                     for step in range(count)))
        path = (f'<path vector-effect="non-scaling-stroke" d="{"".join(markers)}"/>')
        for animate, output, prefix in ((True, moving, "meridian"), (False, still, "still-meridian")):
            clip_id = f"{prefix}-{index}"
            clip_animation = animation("transform", clips, "rotate") if animate else ""
            scale_animation = animation("transform", [f"{value:g} 1" for value in scales], "scale") if animate else ""
            skew_animation = animation("transform", skews, "skewY") if animate else ""
            output.append(
                f'<clipPath id="{clip_id}"><rect x="1.4" y="-130" width="129" height="260" '
                f'transform="rotate({clips[0]:g})">{clip_animation}</rect></clipPath>'
                f'<g transform="scale({scales[0]:g} 1)">{scale_animation}'
                f'<g transform="skewY({skews[0]:g})">{skew_animation}'
                f'<g transform="scale(1 .96592583)"><g clip-path="url(#{clip_id})">'
                f'{path}</g></g></g></g>'
            )
    return "\n".join(moving), "\n".join(still)


def path_data(points):
    return "M" + " ".join(f"{x:g},{y:g}" for x, y in map(xy, points))


def route_path(route, project, front):
    start, end = 0.0, 1.0
    if front:
        # The z-positive part of an arc shorter than pi is a single interval.
        # Search even when both endpoints are behind: the route may rise in front.
        fractions = [step / 32 for step in range(33)]

        def depth(fraction):
            return project(route.at(fraction))[2]

        # z(t) before radial lift is A*cos(theta*t)+B*sin(theta*t).
        # Include its maximum so even a narrow tangent interval is found.
        a = depth(0)
        b = (depth(1) - a * math.cos(route.angle)) / math.sin(route.angle)
        maximum = math.atan2(b, a) % math.tau / route.angle
        if 0 < maximum < 1:
            fractions.append(maximum)
            fractions.sort()
        visible = [i for i, fraction in enumerate(fractions) if depth(fraction) >= 0]
        if not visible:
            # Continue at the point of tangency on the hidden side of the limb.
            start = end = max((0, 1, *([maximum] if maximum < 1 else [])), key=depth)
        else:
            first, last = visible[0], visible[-1]

            def crossing(low, high):
                low_is_front = depth(low) >= 0
                for _ in range(15):
                    middle = (low + high) / 2
                    if (depth(middle) >= 0) == low_is_front:
                        low = middle
                    else:
                        high = middle
                return (low + high) / 2

            start = crossing(fractions[first - 1], fractions[first]) if first else 0
            end = crossing(fractions[last], fractions[last + 1]) if last + 1 < len(fractions) else 1
    return path_data(project(route.at(start + (end - start) * index / 14)) for index in range(15))


def route_markup(routes, front):
    projectors = sample_projections(ROUTE_STEPS)
    paths = []
    for route in routes:
        values = [route_path(route, project, front) for project in projectors]
        paths.append(f'<path d="{values[0]}">{animation("d", values)}</path>')
    return "\n".join(paths)


def packet_opacity(point, fade):
    x, y, z = point
    if z < 0:
        # The rear arc is visible only beyond the projected silhouette.
        fade *= opacity((math.hypot(x, y) - 1) * RADIUS / 1.7)
    return opacity(fade)


def moving_dot(poses, content):
    coordinates = [f"{x:g} {y:g}" for (x, y), _ in poses]
    alphas = [alpha for _, alpha in poses]
    return (f'<g transform="translate({coordinates[0]})" opacity="{alphas[0]:g}">'
            + animation("transform", coordinates, "translate")
            + animation("opacity", alphas) + content + "</g>")


def packet_poses(route, index, projectors):
    poses = []
    previous_fraction, _ = packet_state(-PERIOD / PACKET_STEPS, index)
    for step, project in enumerate(projectors):
        fraction, fade = packet_state(step * PERIOD / PACKET_STEPS, index)
        point = project(route.at(fraction))
        # SMIL interpolates positions between samples. Keep both ends of the
        # sample interval across a packet reset fully transparent.
        alpha = 0 if fraction < previous_fraction else packet_opacity(point, fade)
        poses.append((xy(point), alpha))
        previous_fraction = fraction
    return poses


def traffic_markup(hubs, routes):
    projectors = sample_projections(ROTATION_STEPS)
    movers = []
    for name, hub in hubs.items():
        poses = [(xy(point), opacity(point[2] / 0.19)) for point in (p(hub) for p in projectors)]
        primary = name == "Edmonton"
        outer, inner = (3.8, 1.85) if primary else (2.6, 1.25)
        movers.append(moving_dot(poses, f'<circle r="{outer}" fill="#64e8d5" opacity=".27"/>'
                                        f'<circle r="{inner}" fill="#b2f8e4"/>'))
    projectors = sample_projections(PACKET_STEPS)
    for index, route in enumerate(routes):
        poses = packet_poses(route, index, projectors)
        movers.append(moving_dot(poses, '<circle r="2.35" fill="#61f4cb" opacity=".27"/>'
                                       '<circle r="1.25" fill="#d0fff1"/>'))
    return "\n".join(movers)


def no_motion(markup):
    return re.sub(r'<animate(?:Transform)?\b[^>]*/>', '', markup)


def globe_markup(land, hubs, routes):
    points, static_points = land_markup(land)
    rear = route_markup(routes, False)
    front = route_markup(routes, True)
    traffic = traffic_markup(hubs, routes)
    layers = f'''<g mask="url(#network-rear)" stroke="#50a2c4" stroke-opacity=".43" stroke-width=".85" fill="none">
{rear}
</g>
<g clip-path="url(#earthClip)" stroke="#6ac9df" stroke-opacity=".61" stroke-width=".85" fill="none">
{front}
</g>
{traffic}'''
    # The static geometry uses the exact first pose.
    return f'''{START}
{CHROME_ORIGIN}
<style>
.network-globe-still {{ display:none }}
@media (prefers-reduced-motion: reduce) {{
  .network-globe-motion {{ display:none }}
  .network-globe-still {{ display:inline }}
}}
</style>
<defs>
  <mask id="network-rear" maskUnits="userSpaceOnUse" x="-135" y="-135" width="270" height="270">
    <rect x="-135" y="-135" width="270" height="270" fill="white"/>
    <circle r="119" fill="black"/>
  </mask>
</defs>
<circle r="143" fill="none" stroke="#6dc8e0" stroke-opacity=".10" stroke-dasharray="2 8"/>
<circle r="131" fill="none" stroke="#6dc8e0" stroke-opacity=".16"/>
<circle r="119" fill="url(#sphere)"/>
<g class="network-globe-motion">
<g clip-path="url(#earthClip)" fill="none" stroke="#62bcd7" stroke-opacity=".69" stroke-width="1.52" stroke-linecap="round">
<g transform="rotate(12)">
{points}
</g>
</g>
{layers}
</g>
<g class="network-globe-still">
<g clip-path="url(#earthClip)" fill="none" stroke="#62bcd7" stroke-opacity=".69" stroke-width="1.52" stroke-linecap="round">
<g transform="rotate(12)">
{static_points}
</g>
</g>
{no_motion(layers)}
</g>
<circle r="119" fill="none" stroke="#8cefe1" stroke-opacity=".48" stroke-width="1.10"/>
</g>
{END}'''


def replace_globe(svg, globe):
    pattern = re.escape(START) + r".*?" + re.escape(END) if START in svg else (
        re.escape(CHROME_ORIGIN) + r'.*?</g>\s*(?=<g font-family="Arial, Helvetica, sans-serif" font-size="11")'
    )
    if len(re.findall(pattern, svg, flags=re.S)) != 1:
        raise ValueError("Expected exactly one globe in the banner")
    return re.sub(pattern, lambda match: globe + ("\n\n" if START not in svg else ""), svg, flags=re.S)



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "assets/header.svg")
    args = parser.parse_args()
    svg = (ROOT / "assets/header.svg").read_bytes().decode("utf-8")
    newline = "\r\n" if "\r\n" in svg else "\n"
    svg = svg.replace("\r\n", "\n")
    land = land_points(Path(__file__).with_name("ne_110m_land.geojson"))
    hubs = {name: geographic(*position) for name, position in CITIES.items()}
    routes = [Route(hubs[start], hubs[end]) for start, end in LINKS]
    result = replace_globe(svg, globe_markup(land, hubs, routes))
    args.output.write_bytes(result.replace("\n", newline).encode("utf-8"))
    print(f"{len(land)} land points, {len(hubs)} hubs, {len(routes)} routes, "
          f"{args.output.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
