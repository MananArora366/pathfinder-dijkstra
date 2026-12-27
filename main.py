# =============================================================
# Module: main.py
# Project Area: PathFinder
# Purpose: Implements the runtime logic for this project component.
# Notes: Keep this file focused on one responsibility so future
# maintenance remains straightforward.
# =============================================================

from graph import load_graph_from_json, prompt_for_vertex, select_graph_filename


# TASK 5: RUNNING THE PROGRAM ON JSON GRAPHS
def main():
    while True:
        filename = select_graph_filename()
        if filename is None:
            print("Goodbye!")
            break

        # A bad graph file should not end the program, so report it and go on.
        try:
            graph = load_graph_from_json(filename)
            start = prompt_for_vertex(graph, "Start", "A")
            end = prompt_for_vertex(graph, "End", "Z")
            path, distance = graph.dijkstra(start, end)
            print(f"File: {filename}")
            print(f"Shortest path: {' -> '.join(path)}")
            print(f"Total distance: {distance}")
        except (ValueError, TypeError, OSError) as error:
            print(f"Error while processing {filename}: {error}")

        print()


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
