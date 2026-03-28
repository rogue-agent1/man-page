#!/usr/bin/env python3
"""man_page - Generate man page formatted docs from a simple spec."""
import sys, textwrap, json

def generate(spec):
    name = spec.get('name','tool')
    desc = spec.get('description','A tool.')
    usage = spec.get('usage','tool [OPTIONS]')
    options = spec.get('options', [])
    examples = spec.get('examples', [])
    author = spec.get('author','')
    
    lines = []
    lines.append(f"{name.upper()}(1){'':>20}User Commands{'':>20}{name.upper()}(1)")
    lines.append('')
    lines.append('NAME')
    lines.append(f'       {name} - {desc}')
    lines.append('')
    lines.append('SYNOPSIS')
    lines.append(f'       {usage}')
    lines.append('')
    if options:
        lines.append('OPTIONS')
        for opt in options:
            lines.append(f"       {opt.get('flag','')}")
            lines.append(f"              {opt.get('desc','')}")
        lines.append('')
    if examples:
        lines.append('EXAMPLES')
        for ex in examples:
            lines.append(f'       {ex}')
        lines.append('')
    if author:
        lines.append('AUTHOR')
        lines.append(f'       {author}')
    return '\n'.join(lines)

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: man_page.py SPEC.json [-o FILE]"); return
    spec = json.loads(open(args[0]).read())
    out = generate(spec)
    if '-o' in args:
        with open(args[args.index('-o')+1], 'w') as f: f.write(out)
    else:
        print(out)

if __name__ == '__main__': main()
