import math
import unittest
from pathlib import Path

from generate_globe import (
    CITIES, LINKS, PACKET_STEPS, PERIOD, Route, camera, geographic, land_points,
    meridian_pose, packet_opacity, packet_poses, packet_state, route_path, sample_projections, xy,
)


class GlobeTests(unittest.TestCase):
    def setUp(self):
        self.hubs = {name: geographic(*position) for name, position in CITIES.items()}
        self.routes = [Route(self.hubs[a], self.hubs[b]) for a, b in LINKS]

    def test_geography_and_shared_longitude_animation(self):
        land = land_points(Path(__file__).with_name("ne_110m_land.geojson"))
        self.assertGreater(len(land), 1200)
        self.assertFalse(any(abs(lat) < 8 and -145 < lon < -130 for lat, lon in land))
        for lat, lon in land[::31]:
            for angle in (0, 1, 3, 6.2):
                actual = camera(angle)(geographic(lat, lon))
                phased = camera(angle - math.radians(lon))(geographic(lat, 0))
                self.assertLess(math.dist(actual, phased), 1e-12)
                self.assertAlmostEqual(math.hypot(*actual), 1)
                self.assertLess(math.dist(actual, camera(angle + math.tau)(geographic(lat, lon))), 1e-12)

    def test_meridian_transforms_and_clip_match_orthographic_projection(self):
        roll = math.radians(12)
        for latitude in range(-87, 90, 9):
            lat = math.radians(latitude)
            u, v = math.cos(lat), -math.sin(lat)
            for longitude in range(-178, 180, 13):
                for angle in (0, 1, 3, 6.2):
                    scale, skew, clip = meridian_pose(longitude, angle)
                    east = scale * u
                    down = math.cos(math.radians(15)) * v + math.tan(math.radians(skew)) * u
                    rotated = (math.cos(roll) * east - math.sin(roll) * down,
                               math.sin(roll) * east + math.cos(roll) * down)
                    x, y, depth = camera(angle)(geographic(latitude, longitude))
                    self.assertLess(math.dist(rotated, (x, -y)), 0.00001)
                    normal = math.radians(clip)
                    clip_distance = u * math.cos(normal) + v * math.sin(normal)
                    if abs(depth) > 0.00001:
                        self.assertEqual(clip_distance > 0, depth > 0)

    def test_routes_share_hub_positions_and_follow_the_great_circle(self):
        self.assertEqual(set(self.hubs), {name for link in LINKS for name in link})
        for route, (a, b) in zip(self.routes, LINKS):
            self.assertEqual(route.at(0), self.hubs[a])
            self.assertEqual(route.at(1), self.hubs[b])
            for step in range(1, 20):
                f = step / 20
                point = route.at(f)
                self.assertAlmostEqual(math.hypot(*point), 1 + route.lift * math.sin(math.pi * f))
                cosine = sum(x * y for x, y in zip(point, route.start)) / math.hypot(*point)
                self.assertAlmostEqual(math.acos(cosine), f * route.angle)
            for project in sample_projections(24):
                path = route_path(route, project, False)[1:].split()
                for pair, hub in ((path[0], route.start), (path[-1], route.end)):
                    self.assertEqual(tuple(map(float, pair.split(","))), xy(project(hub)))

    def test_packets_follow_routes_and_reset_while_hidden(self):
        projectors = sample_projections(PACKET_STEPS)
        for index, route in enumerate(self.routes):
            poses = packet_poses(route, index, projectors)
            for step, project in enumerate(projectors):
                fraction, alpha = packet_state(step * PERIOD / PACKET_STEPS, index)
                previous, _ = packet_state((step - 1) * PERIOD / PACKET_STEPS, index)
                point = project(route.at(fraction))
                self.assertEqual(poses[step][0], xy(point))
                if fraction < previous:
                    self.assertEqual((poses[step - 1][1], poses[step][1]), (0, 0))
                else:
                    self.assertEqual(poses[step][1], packet_opacity(point, alpha))
                if poses[step - 1][1] > 0 or poses[step][1] > 0:
                    self.assertLess(math.dist(poses[step - 1][0], poses[step][0]), 5)
            for step in range(0, PACKET_STEPS, 97):
                t = step * PERIOD / PACKET_STEPS
                self.assertAlmostEqual(packet_state(t, index)[0], packet_state(t + PERIOD, index)[0])

    def test_far_side_packet_is_occluded_only_within_the_silhouette(self):
        self.assertEqual(packet_opacity((0.6, 0.6, -0.5), 1), 0)
        self.assertEqual(packet_opacity((1.03, 0, -0.2), 1), 1)
        self.assertEqual(packet_opacity((0, 0, 1), 1), 1)


if __name__ == "__main__":
    unittest.main()
