import json
import os
from pathlib import Path

def validate_path(node, parent_map):
    """
    Validate that a solution node's path is correct by tracing back to root
    """
    path = []
    current_id = node['id']
    
    while current_id is not None:
        current_node = parent_map.get(current_id)
        if current_node is None:
            break
        path.insert(0, current_node)
        current_id = current_node.get('parent_id')
    
    return path

def check_json_file(filepath):
    """
    Check a single JSON file for solutions and validate their paths
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Create a map of node_id -> node for quick lookup
    node_map = {node['id']: node for node in data['nodes']}
    
    # Find all solution nodes
    solutions = [node for node in data['nodes'] if node.get('is_solution', False)]
    
    if not solutions:
        return None
    
    results = {
        'filename': os.path.basename(filepath),
        'solutions_found': len(solutions),
        'solutions': []
    }
    
    for sol in solutions:
        # Build the actual path by traversing parent_id
        actual_path = []
        current_id = sol['id']
        
        while current_id is not None:
            current_node = node_map.get(current_id)
            if current_node is None:
                break
            actual_path.insert(0, {
                'id': current_node['id'],
                'action': current_node.get('action', ''),
                'state': current_node.get('state', '')
            })
            current_id = current_node.get('parent_id')
        
        # Extract path from path_history if available
        path_history = sol.get('path_history', '')
        
        # Check if the solution reaches 24
        final_state = sol.get('state', '')
        observation = sol.get('codeact', {}).get('observation', '')
        
        solution_info = {
            'node_id': sol['id'],
            'depth': sol.get('depth', 0),
            'final_state': final_state,
            'observation': observation,
            'path_length': len(actual_path),
            'path_nodes': [p['id'] for p in actual_path],
            'path_is_valid': len(actual_path) == sol.get('depth', 0) + 1,  # depth+1 because root is depth 0
            'path_history_exists': bool(path_history),
            'reaches_24': '24' in final_state or '24' in observation
        }
        
        results['solutions'].append(solution_info)
    
    return results

def main():
    folder = Path(r'g:\class codes\tree-of-thought-llm\tot tree open ai')
    json_files = sorted(folder.glob('game24_codeact_tree_*.json'))
    
    print(f"Checking {len(json_files)} JSON files...\n")
    print("=" * 100)
    
    files_with_solutions = []
    files_without_solutions = []
    total_solutions = 0
    
    for json_file in json_files:
        result = check_json_file(json_file)
        
        if result is None:
            files_without_solutions.append(json_file.name)
        else:
            files_with_solutions.append(result)
            total_solutions += result['solutions_found']
            
            print(f"\n📁 {result['filename']}")
            print(f"   Solutions found: {result['solutions_found']}")
            
            for i, sol in enumerate(result['solutions'], 1):
                print(f"\n   Solution {i}:")
                print(f"      Node ID: {sol['node_id']}")
                print(f"      Depth: {sol['depth']}")
                print(f"      Path length: {sol['path_length']}")
                print(f"      Path nodes: {' → '.join(map(str, sol['path_nodes']))}")
                print(f"      Path valid: {'✓' if sol['path_is_valid'] else '✗ INVALID'}")
                print(f"      Has path_history: {'✓' if sol['path_history_exists'] else '✗'}")
                print(f"      Reaches 24: {'✓' if sol['reaches_24'] else '✗ DOES NOT REACH 24'}")
                print(f"      Final state: {sol['final_state']}")
                print(f"      Observation: {sol['observation'][:100]}...")
                
                if not sol['path_is_valid']:
                    print(f"      ⚠️ WARNING: Path length ({sol['path_length']}) != depth+1 ({sol['depth']+1})")
                if not sol['reaches_24']:
                    print(f"      ⚠️ WARNING: Solution doesn't seem to reach 24")
    
    print("\n" + "=" * 100)
    print(f"\nSUMMARY:")
    print(f"  Total files checked: {len(json_files)}")
    print(f"  Files with solutions: {len(files_with_solutions)}")
    print(f"  Files without solutions: {len(files_without_solutions)}")
    print(f"  Total solutions found: {total_solutions}")
    
    if files_without_solutions:
        print(f"\n  Files without solutions:")
        for fname in files_without_solutions:
            print(f"    - {fname}")
    
    # Check for any invalid paths
    invalid_paths = []
    non_24_solutions = []
    
    for file_result in files_with_solutions:
        for sol in file_result['solutions']:
            if not sol['path_is_valid']:
                invalid_paths.append((file_result['filename'], sol['node_id']))
            if not sol['reaches_24']:
                non_24_solutions.append((file_result['filename'], sol['node_id']))
    
    if invalid_paths:
        print(f"\n  ⚠️ INVALID PATHS FOUND:")
        for fname, node_id in invalid_paths:
            print(f"    - {fname}, node {node_id}")
    else:
        print(f"\n  ✓ All solution paths are valid!")
    
    if non_24_solutions:
        print(f"\n  ⚠️ SOLUTIONS NOT REACHING 24:")
        for fname, node_id in non_24_solutions:
            print(f"    - {fname}, node {node_id}")
    else:
        print(f"\n  ✓ All solutions reach 24!")

if __name__ == '__main__':
    main()
