import json
import os
from pathlib import Path
from collections import defaultdict

def extract_initial_numbers(data):
    """Extract the initial numbers from the first node's observation"""
    for node in data['nodes']:
        if node.get('id') == 1:  # Root node
            obs = node.get('codeact', {}).get('observation', '')
            # Extract numbers from "Starting numbers: [1, 2, 4, 7]"
            if 'Starting numbers:' in obs:
                import re
                match = re.search(r'\[([\d,\s]+)\]', obs)
                if match:
                    nums = [int(n.strip()) for n in match.group(1).split(',')]
                    return tuple(sorted(nums))
    return None

def check_json_file(filepath):
    """Extract problem and solution info from a JSON file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    initial_nums = extract_initial_numbers(data)
    
    # Find all solution nodes
    solutions = [node for node in data['nodes'] if node.get('is_solution', False)]
    has_solution = len(solutions) > 0
    
    metadata = data.get('metadata', {})
    stats = metadata.get('statistics', {})
    
    return {
        'filename': os.path.basename(filepath),
        'initial_numbers': initial_nums,
        'has_solution': has_solution,
        'num_solutions': len(solutions),
        'total_nodes': stats.get('total_nodes', 0),
        'api_calls': stats.get('api_calls', 0),
        'timestamp': metadata.get('timestamp', '')
    }

def main():
    folder = Path(r'g:\class codes\tree-of-thought-llm\tot tree open ai')
    json_files = sorted(folder.glob('game24_codeact_tree_*.json'))
    
    print(f"Analyzing {len(json_files)} JSON files...\n")
    print("=" * 100)
    
    all_results = []
    problems_dict = defaultdict(list)  # problem -> list of files
    unsolved_problems = []
    
    for json_file in json_files:
        result = check_json_file(json_file)
        all_results.append(result)
        
        if result['initial_numbers']:
            problems_dict[result['initial_numbers']].append(result)
            
            if not result['has_solution']:
                unsolved_problems.append(result)
    
    # Print all problems
    print("\n📊 ALL PROBLEMS:\n")
    for i, (problem, files) in enumerate(sorted(problems_dict.items()), 1):
        print(f"{i}. Numbers: {list(problem)}")
        print(f"   Attempts: {len(files)}")
        solved_count = sum(1 for f in files if f['has_solution'])
        print(f"   Solved: {solved_count}/{len(files)}")
        for f in files:
            status = "✓ SOLVED" if f['has_solution'] else "✗ UNSOLVED"
            if f['has_solution']:
                print(f"      {status} - {f['filename']} ({f['num_solutions']} solution(s))")
            else:
                print(f"      {status} - {f['filename']}")
        print()
    
    # Find duplicates
    print("\n" + "=" * 100)
    print("\n🔄 DUPLICATE PROBLEMS:\n")
    
    duplicates = {prob: files for prob, files in problems_dict.items() if len(files) > 1}
    
    if duplicates:
        for i, (problem, files) in enumerate(sorted(duplicates.items()), 1):
            print(f"{i}. Numbers: {list(problem)}")
            print(f"   Attempted {len(files)} times:")
            for f in files:
                status = f"✓ {f['num_solutions']} solution(s)" if f['has_solution'] else "✗ no solution"
                print(f"      - {f['filename']:<50} {status}")
            print()
    else:
        print("No duplicate problems found - all problems are unique!")
    
    # Print unsolved problems
    print("\n" + "=" * 100)
    print("\n❌ UNSOLVED PROBLEMS:\n")
    
    if unsolved_problems:
        unsolved_by_problem = defaultdict(list)
        for result in unsolved_problems:
            unsolved_by_problem[result['initial_numbers']].append(result)
        
        for i, (problem, files) in enumerate(sorted(unsolved_by_problem.items()), 1):
            print(f"{i}. Numbers: {list(problem)}")
            print(f"   Files:")
            for f in files:
                print(f"      - {f['filename']}")
                print(f"        Total nodes: {f['total_nodes']}, API calls: {f['api_calls']}")
            print()
    else:
        print("All problems were solved! 🎉")
    
    # Summary statistics
    print("\n" + "=" * 100)
    print("\n📈 SUMMARY STATISTICS:\n")
    
    total_files = len(all_results)
    files_with_solutions = sum(1 for r in all_results if r['has_solution'])
    files_without_solutions = total_files - files_with_solutions
    total_solutions = sum(r['num_solutions'] for r in all_results)
    unique_problems = len(problems_dict)
    duplicate_problems = len(duplicates)
    unique_unsolved = len(unsolved_by_problem) if unsolved_problems else 0
    
    print(f"Total files: {total_files}")
    print(f"Files with solutions: {files_with_solutions}")
    print(f"Files without solutions: {files_without_solutions}")
    print(f"Total solutions found: {total_solutions}")
    print(f"Unique problems: {unique_problems}")
    print(f"Duplicate problems: {duplicate_problems}")
    print(f"Unique unsolved problems: {unique_unsolved}")
    
    if unique_problems > 0:
        solve_rate = (unique_problems - unique_unsolved) / unique_problems * 100
        print(f"Problem solve rate: {solve_rate:.1f}%")
    
    # Show which unique problems were solved vs unsolved
    print("\n" + "=" * 100)
    print("\n✅ PROBLEM STATUS BY UNIQUE PROBLEM:\n")
    
    for problem, files in sorted(problems_dict.items()):
        has_any_solution = any(f['has_solution'] for f in files)
        status = "✓ SOLVED" if has_any_solution else "✗ UNSOLVED"
        total_attempts = len(files)
        solved_attempts = sum(1 for f in files if f['has_solution'])
        
        print(f"{status} - {list(problem)}")
        print(f"         Attempts: {solved_attempts}/{total_attempts} successful")

if __name__ == '__main__':
    main()
