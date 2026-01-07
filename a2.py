# Log ambiguity. The handed out version has A, B, G A, C, D on line 1.
# I assume there is a missing comma after G, making it one trace.

log = [
    "A, B, G, A, C, D",
    "A, B, G",
    "A, C, D, E, H, B, J, I, B, H, J, I, B, H, G",
    "A, H, E, I, G",
    "A, C, D, E, H, B, J, I, H, B, G",
    "A, B, H, J, I, H, J, I, G",
    "A, F, H, J, I, H, J, I, H, G",
    "A, C, D, E, H, J, I, H, G",
    "A, B, H, J, I, H, J, I, H, J, G",
    "A, C, D, E, H, J, G",
    "A, F, H, J, I, H, J, G",
    "A, B, H, J, I, H, B, J, I, H, G",
    "A, C, G",
    "A, C, D, E, H, B, J, I, B, H, J, I, B, H, G",
    "A, H, E, J, G",
    "A, C, D, E, H, J, I, H, J, I, G",
    "A, B, H, J, I, H, J, I, G",
    "A, F, H, J, I, H, J, I, H, G",
    "A, C, D, E, H, J, I, H, G",
    "A, B, H, J, I, H, J, I, H, J, G",
    "A, F, H, J, I, H, J, G",
    "A, B, H, J, I, H, J, I, H, G",
    "A, C, D, G",
    "A, C, D, E, H, B, J, I, B, H, J, I, B, H, G",
    "A, H, E, I, G",
    "A, C, D, E, H, B, J, I, H, B, G",
    "A, B, H, J, I, H, J, I, G",
    "A, F, H, J, I, H, J, I, H, G",
    "A, C, D, E, H, J, I, H, G",
    "A, B, H, J, I, H, J, I, H, J, G",
    "A, F, H, J, I, H, J, G",
    "A, B, H, J, I, H, J, I, H, G",
    "A, C, G",
    "A, C, D, E, H, B, J, I, B, H, J, I, B, H, G",
    "A, H, E, J, G",
    "A, C, D, E, H, J, I, H, J, I, G",
    "A, B, H, J, I, H, J, I, G",
    "A, F, H, J, I, H, J, I, H, G",
    "A, C, D, E, H, J, I, H, G",
    "A, B, H, J, I, H, J, I, H, J, G",
    "A, F, H, J, I, H, J, G",
]


# Parse trace to an array
def parse_trace(trace_str):
    return [act.strip() for act in trace_str.split(',')]

# All traces in the log 
traces = [parse_trace(t) for t in log]

# Check if x excludes y holds for a trace
def x_excludes_y(x,y, trace):
    if y not in trace or x not in trace:  
        return True
	
    first_x_index = trace.index(x)

    return y not in trace[first_x_index+1 :]


# Check if x response y holds for a trace
def x_response_y(x,y, trace):
	if x not in trace:
		return True
	
	for i, event in enumerate(trace):
		if event == x:
			if y not in trace[i+1:]:
				return False
	return True

# Check if x conditions y holds for a trace
def x_condtions_y(x,y, trace):
    if y not in trace:
        return True
    
    for i, event in enumerate(trace):
        if event == y:
            if x not in trace[:i]:
                return False
    return True


# Check if pending event is satisfied 
def event_is_pending_and_satisfied(event, trace):
	return event in trace

# Check if a models hold for a trace #
def check_model_1(trace):
	return x_excludes_y('B','A', trace)

def check_model_2(trace):
	return x_excludes_y('A','C', trace)

def check_model_3(trace):
	return x_excludes_y('B','A', trace)

def check_model_4(trace):
	return x_response_y('A','E', trace)

def check_model_5(trace):
	return x_response_y('C','E', trace)

def check_model_6(trace):
	return x_response_y('F','E', trace)

def check_model_7(trace):
    return event_is_pending_and_satisfied('A', trace)

def check_model_8(trace):
    return trace.count('A') == 1

def check_model_9(trace):
    return event_is_pending_and_satisfied('C', trace)

def check_model_10(trace):
    return trace.count('C') == 1

def check_model_11(trace):
    return event_is_pending_and_satisfied('E', trace)

def check_model_12(trace):
    return trace.count('E') == 1

def check_model_13(trace):
    return event_is_pending_and_satisfied('G', trace)

def check_model_14(trace):
    return trace.count('G') == 1

def check_model_15(trace):
    if not x_condtions_y('A', 'G', trace):
        return False
    
    if not x_condtions_y('A','B', trace):
        return False
    
    if not x_condtions_y('G', 'F', trace):
        return False
    
    if not x_excludes_y('F', 'B', trace):
        return False

    if not x_excludes_y('B', 'F', trace):
        return False
    
    return True

def check_model_16(trace):
    if not event_is_pending_and_satisfied('I', trace):
        return False
    
    if not x_excludes_y('I', 'B', trace):
        return False
    
    return True



# ========================= Task 1 =========================
# Loop over all traces and functions and find the count 
# of satisfied traces per model.

def count_conforming_traces(model_num):
    check_functions = {
        1: check_model_1,
        2: check_model_2,
        3: check_model_3,
        4: check_model_4,
        5: check_model_5,
        6: check_model_6,
        7: check_model_7,
        8: check_model_8,
        9: check_model_9,
        10: check_model_10,
        11: check_model_11,
        12: check_model_12,
        13: check_model_13,
        14: check_model_14,
        15: check_model_15,
        16: check_model_16,
    }
    
    check_func = check_functions[model_num]
    count = 0
    
    for trace in traces:
        if check_func(trace):
            count += 1
    
    return count

# ========================= Task 2 =========================
# Find all condition pairs satisfying all 41 traces

# Sorted set of unique events
def get_all_events():
    events = set()
    for trace in traces:
        events.update(trace)
    return sorted(events)

# Test the condition relation of all possible combinations of events and check if it holds for all traces
def discover_conditions():
    all_events = get_all_events()
    conditions = []

    for source in all_events:
        for target in all_events:
            if source != target:
                holds_in_all = True

                for trace in traces:
                    if not x_condtions_y(source, target, trace):
                        holds_in_all = False
                        break
                if holds_in_all:
                    conditions.append((source, target))
    return conditions


def main():
    print("=" * 60)
    print(f"Total number of traces in log: {len(traces)}")
    print("=" * 60)
    print()
    
    print("PART 1: Trace-based conformance")
    print("-" * 60)
    results = []
    
    for model_num in range(1, 17):
        count = count_conforming_traces(model_num)
        results.append(count)
        print(f"Model {model_num:2d}: {count:2d} traces conform")
    
    with open('solution-part1.txt', 'w') as f:
        for count in results:
            f.write(f"{count}\n")
    print()
    print("PART1: Results saved to solution-part1.txt")
    print()

    print("PART 2: Discovering Conditions")
    print("-" * 60)

    conditions = discover_conditions()
    conditions.sort()

    print(f"Found {len(conditions)} condition relations:")
    for source, target in conditions:
        print(f"  {source}, {target}")
    
    with open('solution-part2.txt', 'w') as f:
        for source, target in conditions:
            f.write(f"{source}, {target}\n")
    
    print()
    print("PART 2: Results saved to solution-part2.txt")

if __name__ == "__main__":
    main()
