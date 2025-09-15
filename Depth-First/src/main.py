

def dfs_single_path(graph, start, visited=None):
    if visited is None:
        visited = []
    
    visited = visited + [start]
    
    # Explore all adjacent nodes
    for node in graph.get(start, []):
        if node not in visited:
            visited = dfs_single_path(graph, node, visited)
    
    return visited


def dfs_all_paths(graph, start, end, path=None):

    if path is None:
        path = []
    
    path = path + [start]
    
    # Base case: if we reached the destination
    if start == end:
        return [path]
    
    # If the start node is not in the graph, return empty list
    if start not in graph:
        return []
    
    paths = []
    
    # Explore all adjacent nodes
    for node in graph[start]:
        if node not in path:  # Avoid cycles
            new_paths = dfs_all_paths(graph, node, end, path)
            paths.extend(new_paths)  # More efficient than append loop
    
    return paths


def dfs_with_path_info(graph, start, end, path=None, all_paths=None):

    if path is None:
        path = []
    if all_paths is None:
        all_paths = []
    
    path = path + [start]
    
    if start == end:
        all_paths.append(path.copy())
        return
    
    if start not in graph:
        return
    
    for node in graph[start]:
        if node not in path:
            dfs_with_path_info(graph, node, end, path, all_paths)
    
    return {
        'paths': all_paths,
        'total_paths': len(all_paths),
        'shortest_path': min(all_paths, key=len) if all_paths else None,
        'longest_path': max(all_paths, key=len) if all_paths else None,
        'average_length': sum(len(p) for p in all_paths) / len(all_paths) if all_paths else 0
    }


def visualize_graph(graph):

    print("Graph Structure:")
    print("-" * 20)
    for node, neighbors in graph.items():
        neighbors_str = " -> ".join(neighbors) if neighbors else "No connections"
        print(f"{node}: {neighbors_str}")
    print("-" * 20)


def analyze_complexity():
    analysis = """
    DFS Algorithm Complexity Analysis:
    
    Time Complexity:
    - Worst case: O(V + E) where V = vertices, E = edges
    - For finding all paths: O(V!) in worst case (complete graph)
    - In practice: depends on graph structure and connectivity
    
    Space Complexity:
    - O(V) for the recursion stack in worst case
    - O(V * P) where P is the number of paths (for storing all paths)
    
    Characteristics:
    - Complete: Yes (finds solution if one exists)
    - Optimal: No (doesn't guarantee shortest path)
    - Memory efficient: Uses less memory than BFS
    - Good for: Deep graphs, finding any solution quickly
    """
    return analysis


# Test Cases and Examples
def run_tests():
    print("=" * 60)
    print("DFS PATH FINDING - COMPREHENSIVE TESTING")
    print("=" * 60)
    
    # Test Case 1: Original example
    print("\n1. ORIGINAL TEST CASE")
    graph1 = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'],
        'F': []
    }
    
    visualize_graph(graph1)
    
    print(f"\nSingle DFS traversal from A:")
    single_path = dfs_single_path(graph1, 'A')
    print(f"Path: {' -> '.join(single_path)}")
    
    print(f"\nAll paths from A to F:")
    all_paths = dfs_all_paths(graph1, 'A', 'F')
    for i, path in enumerate(all_paths, 1):
        print(f"Path {i}: {' -> '.join(path)} (Length: {len(path)})")
    
    # Test Case 2: More complex graph with multiple routes
    print("\n\n2. COMPLEX CITY ROUTE EXAMPLE")
    city_graph = {
        'Home': ['Mall', 'Park'],
        'Mall': ['Restaurant', 'Cinema'],
        'Park': ['Restaurant', 'Library'],
        'Restaurant': ['Office'],
        'Cinema': ['Office'],
        'Library': ['Office'],
        'Office': []
    }
    
    visualize_graph(city_graph)
    
    result = dfs_with_path_info(city_graph, 'Home', 'Office')
    print(f"\nRoute Analysis (Home to Office):")
    print(f"Total possible routes: {result['total_paths']}")
    print(f"Shortest route: {' -> '.join(result['shortest_path'])} ({len(result['shortest_path'])} steps)")
    print(f"Longest route: {' -> '.join(result['longest_path'])} ({len(result['longest_path'])} steps)")
    print(f"Average route length: {result['average_length']:.2f} steps")
    
    print(f"\nAll routes:")
    for i, path in enumerate(result['paths'], 1):
        print(f"Route {i}: {' -> '.join(path)}")
    
    # Test Case 3: Disconnected graph
    print("\n\n3. DISCONNECTED GRAPH TEST")
    disconnected_graph = {
        'A': ['B'],
        'B': [],
        'C': ['D'],
        'D': []
    }
    
    visualize_graph(disconnected_graph)
    paths = dfs_all_paths(disconnected_graph, 'A', 'D')
    print(f"Paths from A to D: {paths if paths else 'No path exists!'}")
    
    # Test Case 4: Cycle prevention demonstration
    print("\n\n4. CYCLE PREVENTION TEST")
    cyclic_graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D'],  # B connects back to A
        'C': ['D'],
        'D': []
    }
    
    visualize_graph(cyclic_graph)
    print("Note: Graph contains cycles (A<->B)")
    paths = dfs_all_paths(cyclic_graph, 'A', 'D')
    print(f"Paths from A to D (cycles avoided):")
    for i, path in enumerate(paths, 1):
        print(f"Path {i}: {' -> '.join(path)}")
    
    print("\n" + "=" * 60)
    print("COMPLEXITY ANALYSIS")
    print("=" * 60)
    print(analyze_complexity())


def practical_applications():
    print("\n" + "=" * 60)
    print("PRACTICAL APPLICATIONS")
    print("=" * 60)
    
    applications = {
        "Route Planning": {
            "description": "Finding paths between locations in a city",
            "example": "GPS navigation, delivery route planning"
        },
        "Maze Solving": {
            "description": "Finding exit paths in maze-like structures",
            "example": "Robot navigation, game AI pathfinding"
        },
        "Social Networks": {
            "description": "Analyzing connections between people",
            "example": "Friend suggestions, community detection"
        },
        "Dependency Resolution": {
            "description": "Checking for circular dependencies in systems",
            "example": "Software build systems, project scheduling"
        },
        "Web Crawling": {
            "description": "Systematically exploring web pages",
            "example": "Search engine indexing, site mapping"
        }
    }
    
    for app, details in applications.items():
        print(f"\n{app}:")
        print(f"  Description: {details['description']}")
        print(f"  Example: {details['example']}")


if __name__ == "__main__":
    # Run all tests and demonstrations
    run_tests()
    practical_applications()
    
    print("\n" + "=" * 60)
    print("EXERCISE COMPLETED SUCCESSFULLY!")
    print("=" * 60)
