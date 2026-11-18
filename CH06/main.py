"""
Lab: Six Degrees -- Graph Modeling & Breadth-First Search
Chapter 6 concepts: representing a network as a graph (dict of lists),
and using a queue-based BFS to answer "is there a path?" and
"what's the shortest path?", plus a topological sort mini-exercise.

Fill in the TODO sections. Do not change the shape of the data
structures or the function signatures.
"""

import collections

# ---------------------------------------------------------------------------
# PART 1 DATA: a small professional/social network
# graph["you"] = ["alice", "bob", "claire"]  <-- book's exact pattern
# NOTE: this graph deliberately contains a CYCLE (peggy -> you) so that
# your search() function MUST use a `searched` set or it will hang forever!
# ---------------------------------------------------------------------------
network = {
    "you": ["alice", "bob", "claire"],
    "alice": ["peggy"],
    "bob": ["anuj", "peggy"],
    "claire": ["thom", "jonny"],
    "peggy": ["you", "maria"],   # cycle back to "you"!
    "anuj": [],
    "thom": ["diego"],
    "jonny": ["sam"],
    "maria": ["lee"],
    "diego": [],
    "sam": [],
    "lee": [],
}

# Which skill(s) each person has. Used by person_has_skill().
skills = {
    "you": ["project_management"],
    "alice": ["design"],
    "bob": ["sales"],
    "claire": ["marketing"],
    "peggy": ["finance"],
    "anuj": ["manufacturing"],
    "thom": ["design"],
    "jonny": ["sales"],
    "maria": ["manufacturing"],
    "diego": ["python"],
    "sam": ["python"],
    "lee": ["manufacturing"],
}

def person_has_skill(name, skill_to_find):
    """
    Return True if `name` has `skill_to_find` in the skills dict, else False.
    This is the book's `person_is_seller` analog.
    """
    person_skills = skills.get(name, [])
    return skill_to_find in person_skills

def search(start_name, skill_to_find):
    """
    Perform a standard BFS to find if anyone reachable from start_name has skill_to_find.
    """
    search_queue = collections.deque()
    search_queue.extend(network.get(start_name, []))
    searched = set()
    
    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                return True
            else:
                search_queue.extend(network.get(person, []))
                searched.add(person)
                
    return False

# ---------------------------------------------------------------------------
# PART 2: shortest path (degree of separation), not just True/False
# ---------------------------------------------------------------------------
def search_shortest_path(start_name, skill_to_find):
    """
    Same idea as search(), but return the SHORTEST number of hops (int)
    from start_name to the first person with skill_to_find.
    Return -1 if no one in the network has the skill.
    """
    search_queue = collections.deque()
    for neighbor in network.get(start_name, []):
        search_queue.append((neighbor, 1))
    
    searched = set()
    
    while search_queue:
        person, distance = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                return distance
            else:
                for neighbor in network.get(person, []):
                    search_queue.append((neighbor, distance + 1))
                searched.add(person)
                
    return -1

def search_with_path(start_name, skill_to_find):
    """
    BONUS/stretch: same as search_shortest_path, but also reconstruct and
    return the actual path as a list of names, e.g. ["you", "bob", "anuj"].
    Return an empty list [] if no one is found.
    """
    search_queue = collections.deque(network.get(start_name, []))
    searched = {start_name}    
    came_from = {start_name: None}
    for neighbor in network.get(start_name, []):
        came_from[neighbor] = start_name
        
    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                path = []
                curr = person
                while curr is not None:
                    path.append(curr)
                    curr = came_from.get(curr)
                path.reverse()
                return path
            else: 
                for neighbor in network.get(person, []):
                    if neighbor not in came_from:
                        came_from[neighbor] = person
                        search_queue.append(neighbor)
                searched.add(person)
                
    return []

# ---------------------------------------------------------------------------
# PART 3: topological sort mini-exercise
# A small DAG modeling steps to set up a GitHub Classroom assignment.
# ---------------------------------------------------------------------------
# dependency_graph[step] = [steps that must happen BEFORE `step`]
dependency_graph = {
    "create_repo_template": [],
    "write_starter_code": ["create_repo_template"],
    "write_tests": ["write_starter_code"],
    "create_classroom_assignment": ["write_starter_code", "write_tests"],
    "invite_students": ["create_classroom_assignment"],
    "grade_submissions": ["invite_students"],
}

# A proposed ordering to check for validity (Exercise 6.3 style)
proposed_order = [
    "create_repo_template",
    "write_starter_code",
    "write_tests",
    "create_classroom_assignment",
    "invite_students",
    "grade_submissions",
]

def is_valid_order(order, dep_graph):
    """
    Return True if `order` is a valid topological ordering of dep_graph,
    i.e. every step appears only after all of its dependencies.
    """
    positions = {step: index for index, step in enumerate(order)}
    
    for step, dependencies in dep_graph.items():
        step_pos = positions[step]
        for dep in dependencies:
            dep_pos = positions[dep]
            if dep_pos >= step_pos:
                return False
    return True

def topological_sort(dep_graph):
    """
    Return a valid topological ordering (list of step names) of dep_graph.
    """
    order = []
    
    while len(order) < len(dep_graph):
        for step, dependencies in dep_graph.items():
            if step in order:
                continue
            
            all_deps_met = True
            for dep in dependencies:
                if dep not in order:
                    all_deps_met = False
                    break
            
            if all_deps_met:
                order.append(step)
                break
                
    return order

if __name__ == "__main__":
    # Part 1: is there a path to someone in manufacturing?
    found_manufacturing = search("you", "manufacturing")
    print("Part 1 (Manufacturing):", found_manufacturing)

    # Part 1: is there a path to someone who knows python?
    found_python = search("you", "python")
    print("Part 1 (Python):", found_python)

    # Part 2: shortest path (degree of separation) to someone in manufacturing
    distance_manufacturing = search_shortest_path("you", "manufacturing")
    print("Part 2 (Distance to Manufacturing):", distance_manufacturing)

    # Part 2 bonus: actual path to someone who knows python
    path_to_python = search_with_path("you", "python")
    print("Part 2 Bonus (Path to Python):", path_to_python)

    # Part 3: check whether the proposed ordering is valid
    order_is_valid = is_valid_order(proposed_order, dependency_graph)
    print("Part 3 (Is Order Valid):", order_is_valid)

    # Part 3: compute a topological ordering ourselves
    computed_order = topological_sort(dependency_graph)
    print("Part 3 (Computed Order):", computed_order)