"""Score schedules and prepare prompts for a text-only chat."""
import argparse
import json
from pathlib import Path
from statistics import fmean

from core import evaluate, parse_tree, strict_json

HERE = Path(__file__).resolve().parent
INPUT_CASES = HERE / 'input_cases'
REFERENCE = HERE / 'llm_reference'


def load(path):
    data = strict_json(Path(path).read_text(encoding='utf-8'))
    tree = parse_tree(data)
    if tree.n < 2:
        raise ValueError('release cases require n>=2 and positive nonroot total value')
    return data, tree


def score_all(path):
    case_numbers = {str(number): number for number in range(1, 27)}
    seen = set()
    results = []
    with Path(path).open(encoding='utf-8') as answers:
        for line_number, line in enumerate(answers, 1):
            try:
                entry = strict_json(line)
            except ValueError as exc:
                raise ValueError(f'line {line_number}: {exc}') from exc
            if not isinstance(entry, dict) or len(entry) != 1:
                raise ValueError(f'line {line_number}: expected one case key and its schedule')
            case_id, schedule = next(iter(entry.items()))
            if case_id not in case_numbers:
                raise ValueError(f'line {line_number}: unknown case {case_id!r}. Use keys "1" to "26".')
            case = case_numbers[case_id]
            if case in seen:
                raise ValueError(f'line {line_number}: case {case} appears more than once')
            seen.add(case)
            _, tree = load(INPUT_CASES / f'{case}.json')
            result = evaluate(tree, {'schedule': schedule})
            result.pop('trace')
            results.append({'case': case, **result})

    count = len(results)
    return {
        'cases_tested': count,
        'average_score': fmean(result['score'] for result in results) if count else None,
        'results': results,
    }


def reference_context(case, data, tree):
    rows = [
        [v, tree.parent[v], tree.depth[v], tree.values[v], list(tree.children[v])]
        for v in tree.order
    ]
    # The supplied reference transcripts used this wording on cases 1–8.
    comparison = 'All three compared prompts' if case.stem in map(str, range(1, 9)) else 'All compared prompts'
    return (
        '\n\nThe following breadth-first topology rows repeat the same input facts '
        'using original vertex IDs. Each row is [id,parent,depth,own_value,children]. '
        'IDs remain arbitrary. These are not computed subtree values, recommended '
        f'actions, or reference solutions. {comparison} receive exactly these same rows '
        'and INSTANCE. Return original vertex IDs.\nTOPOLOGY ROWS\n'
        + json.dumps(rows, separators=(',', ':'))
        + '\n\nINSTANCE\n'
        + json.dumps(data, sort_keys=True, separators=(',', ':'))
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='mode', required=True)
    score = sub.add_parser('score', help='Score one saved schedule.')
    score.add_argument('case', type=Path)
    score.add_argument('response', type=Path)
    score.add_argument('--trace', action='store_true')
    batch = sub.add_parser('score-all', help='Score the cases listed in a JSONL file.')
    batch.add_argument('response', type=Path)
    export = sub.add_parser('export', help='Write a prompt and case as plain text.')
    export.add_argument('case', type=Path)
    export.add_argument('--prompt', type=Path, help='Use your own prompt and append the case JSON.')
    export.add_argument('--out', required=True, type=Path)
    args = ap.parse_args()
    try:
        if args.mode == 'score-all':
            print(json.dumps(score_all(args.response), indent=2))
            return

        data, tree = load(args.case)
        if args.mode == 'score':
            result = evaluate(tree, args.response.read_text(encoding='utf-8'))
            if not args.trace:
                result.pop('trace')
            print(json.dumps(result, indent=2))
            return
        if args.prompt:
            prompt = args.prompt.read_text(encoding='utf-8')
            text = prompt + '\n\nINSTANCE\n' + json.dumps(data, separators=(',', ':'))
        else:
            prompt = (REFERENCE / 'prompt.txt').read_text(encoding='utf-8')
            text = prompt + reference_context(args.case, data, tree)
        args.out.write_text(text, encoding='utf-8')
    except (OSError, ValueError) as exc:
        ap.error(str(exc))


if __name__ == '__main__':
    main()
