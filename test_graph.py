import unittest

from graph import build_graph_from_triples, load_graph_from_json


class DijkstraTests(unittest.TestCase):
    def path(self, triples, start="A", end="Z"):
        return build_graph_from_triples(triples).dijkstra(start, end)

    def test_shortest_is_not_the_fewest_edges(self):
        triples = [["A", "Z", 10], ["A", "B", 1], ["B", "Z", 2]]
        self.assertEqual(self.path(triples), (["A", "B", "Z"], 3))

    def test_edges_work_both_ways(self):
        self.assertEqual(self.path([["Z", "A", 4]]), (["A", "Z"], 4))

    def test_start_equals_end(self):
        self.assertEqual(self.path([["A", "Z", 4]], "A", "A"), (["A"], 0))

    def test_problems_are_reported(self):
        for triples in (
            [["A", "Z", -1]],                  # negative weight
            [["A", "Z", None]],                # missing weight
            [["A", "B", 1], ["C", "Z", 1]],    # no route
            [["A", "B", 1]],                   # Z does not exist
        ):
            with self.assertRaises(ValueError):
                self.path(triples)

    def test_bundled_graph(self):
        _, distance = load_graph_from_json("my_graph.jsn").dijkstra("A", "Z")
        self.assertEqual(distance, 13)


if __name__ == "__main__":
    unittest.main()
