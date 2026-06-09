import json
from pathlib import Path

# Problems provided by user
user_problems = [
    [4, 5, 6, 10],
    [1, 2, 4, 7],
    [2, 5, 8, 11],
    [3, 4, 4, 13],
    [6, 7, 8, 9],
    [1, 11, 11, 13],
    [1, 8, 10, 11],
    [2, 3, 6, 9],
    [1, 3, 5, 9],
    [3, 3, 7, 12],
    [4, 5, 7, 9],
    [1, 2, 8, 13],
    [4, 6, 6, 9],
    [1, 4, 4, 8],
    [1, 5, 10, 11],
    [3, 4, 6, 11],
    [2, 4, 8, 9],
    [1, 4, 5, 13],
    [2, 2, 7, 12],
    [3, 3, 6, 7],
    [1, 5, 9, 13],
    [5, 6, 7, 13]
]

# Normalize to sorted tuples
user_problems_set = set(tuple(sorted(p)) for p in user_problems)

def extract_initial_numbers(data):
    """Extract the initial numbers from the first node's observation"""
    for node in data['nodes']:
        if node.get('id') == 1:  # Root node
            obs = node.get('codeact', {}).get('observation', '')
            if 'Starting numbers:' in obs:
                import re
                match = re.search(r'\[([\d,\s]+)\]', obs)
                if match:
                    nums = [int(n.strip()) for n in match.group(1).split(',')]
                    return tuple(sorted(nums))
    return None

# Extract problems from JSON files
folder = Path(r'g:\class codes\tree-of-thought-llm\tot tree open ai')
json_files = sorted(folder.glob('game24_codeact_tree_*.json'))

found_problems = set()
file_to_problem = {}

for json_file in json_files:
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    initial_nums = extract_initial_numbers(data)
    if initial_nums:
        found_problems.add(initial_nums)
        file_to_problem[json_file.name] = initial_nums

print("=" * 100)
print("COMPARISON: User's List vs JSON Files")
print("=" * 100)

print(f"\n📋 User provided: {len(user_problems_set)} problems")
print(f"📁 JSON files contain: {len(found_problems)} problems")

# Check if they match
if user_problems_set == found_problems:
    print("\n✅ PERFECT MATCH! All problems match exactly.\n")
else:
    print("\n⚠️ MISMATCH DETECTED!\n")
    
    # Find problems in user's list but not in files
    missing_from_files = user_problems_set - found_problems
    if missing_from_files:
        print(f"❌ In user's list but NOT in JSON files ({len(missing_from_files)}):")
        for prob in sorted(missing_from_files):
            print(f"   {list(prob)}")
        print()
    
    # Find problems in files but not in user's list
    extra_in_files = found_problems - user_problems_set
    if extra_in_files:
        print(f"➕ In JSON files but NOT in user's list ({len(extra_in_files)}):")
        for prob in sorted(extra_in_files):
            print(f"   {list(prob)}")
            # Find which file has this problem
            for fname, p in file_to_problem.items():
                if p == prob:
                    print(f"      → {fname}")
        print()

# Show all problems side by side
print("\n" + "=" * 100)
print("DETAILED COMPARISON:")
print("=" * 100)

all_problems = sorted(user_problems_set | found_problems)

print(f"\n{'Problem':<25} {'In User List':<15} {'In JSON Files':<15} {'File'}")
print("-" * 100)

for prob in all_problems:
    in_user = "✓" if prob in user_problems_set else "✗"
    in_files = "✓" if prob in found_problems else "✗"
    
    # Find file name
    fname = ""
    for f, p in file_to_problem.items():
        if p == prob:
            fname = f
            break
    
    print(f"{str(list(prob)):<25} {in_user:<15} {in_files:<15} {fname}")

print("\n" + "=" * 100)
print(f"Total unique problems: {len(all_problems)}")
print("=" * 100)
