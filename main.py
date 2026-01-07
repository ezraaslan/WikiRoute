import wikipedia
from collections import deque

def find_wikipedia_path(start_title, target_title, max_depth=4):
    """Finds a path from start_title to target_title using BFS."""
    queue = deque([(start_title, [start_title])])
    visited = set([start_title])
    depth = 0
    while queue and depth <= max_depth:
        for _ in range(len(queue)):
            current_title, path = queue.popleft()
            try:
                page = wikipedia.page(current_title)
                links = page.links
            except (wikipedia.DisambiguationError, wikipedia.PageError):
                continue
            for link in links:
                if link == target_title:
                    return path + [link]
                if link not in visited:
                    visited.add(link)
                    queue.append((link, path + [link]))
        depth += 1
    return None

if __name__ == "__main__":
    start = "Yoshi's New Island"
    target = "Isometric video game graphics"
    print(f"Finding path from '{start}' to '{target}'...")
    path = find_wikipedia_path(start, target)
    if path:
        print("Path found:")
        for step in path:
            print("->", step, end='')
    else:
        print("No path found within depth limit.")