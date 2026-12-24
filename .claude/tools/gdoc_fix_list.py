"""Build the `update_doc` calls that write findings/FIX_LIST.md into the "Fix list" tab of the review doc.

Usage:
  py -I gdoc_fix_list.py steps  FIX_LIST.md
      print how many steps there are and what each one writes.
  py -I gdoc_fix_list.py step N FIX_LIST.md DOC.json TAB_ID > update.json
      N is 1-based. DOC.json is the full `read_doc` result, read right before this step.
      Output: {"requests": [...], "writeControl": {"requiredRevisionId": ...}} for update_doc.
      Run the steps in order, re-reading the doc between steps.
  py -I gdoc_fix_list.py check FIX_LIST.md DOC.json TAB_ID
      compare the text of the tab with FIX_LIST.md and report headings, bullets and tables.

Markdown it understands: "# " title, "## " heading 2, "### " heading 3, "- **Label:** text" bullet with a bold
label, "- text" bullet, "1. text" numbered item, "TABLE: a | b | c" followed by "ROW: a | b | c" lines, and
plain paragraphs. Only the standard library is used.

How the positions work: a text step inserts one block at the end of the tab and styles it by range, so no
positions shift inside a step. A step that is followed by a table ends without a newline, so the table goes
into the tab's last paragraph and Google's empty paragraph after the table takes the next text.
"""
import json
import re
import sys

BULLET = 'BULLET_DISC_CIRCLE_SQUARE'
NUMBER = 'NUMBERED_DECIMAL_ALPHA_ROMAN'
TEXT_LIMIT = 16000   # characters of text in one text step
FILL_ROWS = 40       # rows of a long table filled in one step
u16 = lambda s: len(s.encode('utf-16-le')) // 2


# ---------------------------------------------------------------- parse
def parse(path):
    """Return a list of blocks: ('para', kind, label, text) or ('table', rows)."""
    blocks, rows, in_words = [], None, False
    for line in open(path, encoding='utf-8').read().split('\n'):
        if not line.strip():
            continue
        if line.startswith('TABLE: ') or line.startswith('ROW: '):
            cells = [c.strip() for c in line.split(': ', 1)[1].split('|')]
            if line.startswith('TABLE: '):
                rows = [cells]
                blocks.append(('table', rows))
            else:
                rows.append(cells)
            continue
        m = re.match(r'(#{1,3}) (.*)', line)
        if m:
            kind = {1: 'title', 2: 'h2', 3: 'h3'}[len(m.group(1))]
            blocks.append(('para', kind, '', m.group(2)))
            if kind != 'title':
                in_words = m.group(2).startswith('Words used')
            continue
        m = re.match(r'- \*\*(.+?)\*\* ?(.*)', line)
        if m:
            blocks.append(('para', 'bullet', m.group(1), m.group(2)))
            continue
        if line.startswith('- '):
            blocks.append(('para', 'bullet', '', line[2:]))
            continue
        m = re.match(r'\d+\. (.*)', line)
        if m:
            blocks.append(('para', 'number', '', m.group(1)))
            continue
        label = ''
        if in_words:
            m = re.match(r'([^:]{1,40}:)( .*)', line)
            if m:
                label, line = m.group(1), m.group(2).lstrip()
        blocks.append(('para', 'normal', label, line))
    return blocks


def para_text(b):
    return (b[2] + ' ' + b[3]).strip() if b[2] else b[3]


def make_steps(blocks):
    """Group blocks into steps: ('text', [paras]), ('table_new', rows), ('table_fill', rows, first, last)."""
    steps, cur, size = [], [], 0
    for b in blocks:
        if b[0] == 'table':
            if cur:
                steps.append(('text', cur)); cur, size = [], 0
            rows = b[1]
            if len(rows) <= 12:
                steps.append(('table_all', rows))
            else:
                steps.append(('table_new', rows))
                last = len(rows)
                while last > 0:
                    first = max(0, last - FILL_ROWS)
                    steps.append(('table_fill', rows, first, last))
                    last = first
            continue
        cur.append(b); size += len(para_text(b)) + 1
        if size >= TEXT_LIMIT:
            steps.append(('text', cur)); cur, size = [], 0
    if cur:
        steps.append(('text', cur))
    return steps


# ---------------------------------------------------------------- read the doc
def tab_body(doc, tab):
    for t in doc['tabs']:
        if t['tabProperties']['tabId'] == tab:
            return t['documentTab']['body']['content']
    sys.exit('tab %s not found' % tab)


def tab_end(doc, tab):
    return tab_body(doc, tab)[-1]['endIndex']


def last_table_start(doc, tab):
    starts = [e['startIndex'] for e in tab_body(doc, tab) if 'table' in e]
    return starts[-1]


# ---------------------------------------------------------------- build requests
def rng(a, b, tab):
    return {'startIndex': a, 'endIndex': b, 'tabId': tab}


def text_step(paras, doc, tab, follows_text, is_last, followed_by_table):
    end = tab_end(doc, tab)
    at = end - 1            # inside the tab's last paragraph
    lines = [para_text(p) for p in paras]
    body = '\n'.join(lines)
    if not (is_last or followed_by_table):
        pass
    lead = '\n' if follows_text else ''
    text = lead + body
    # A step ends without a newline: the tab's own final newline closes the last paragraph.
    base = at + len(lead)
    reqs = [{'insertText': {'location': {'index': at, 'tabId': tab}, 'text': text}}]
    total = u16(body)
    whole = rng(base, base + total + (0 if True else 1), tab)
    # the final paragraph of the step ends at the tab's final newline, so include it in style ranges
    whole_para = rng(base, base + total + 1, tab)
    reqs.append({'updateParagraphStyle': {'range': whole_para, 'paragraphStyle': {'namedStyleType': 'NORMAL_TEXT'},
                                          'fields': 'namedStyleType'}})
    reqs.append({'deleteParagraphBullets': {'range': whole_para}})
    reqs.append({'updateTextStyle': {'range': whole, 'textStyle': {'bold': False}, 'fields': 'bold'}})
    pos = base
    groups = []          # consecutive bullet / number runs
    bolds = []
    for p, line in zip(paras, lines):
        start, stop = pos, pos + u16(line)
        kind = p[1]
        if kind in ('title', 'h2', 'h3'):
            style = {'title': 'TITLE', 'h2': 'HEADING_2', 'h3': 'HEADING_3'}[kind]
            reqs.append({'updateParagraphStyle': {'range': rng(start, stop + 1, tab),
                                                  'paragraphStyle': {'namedStyleType': style},
                                                  'fields': 'namedStyleType'}})
        elif kind in ('bullet', 'number'):
            if groups and groups[-1][0] == kind and groups[-1][2] == start:
                groups[-1][2] = stop + 1
            else:
                groups.append([kind, start, stop + 1])
        if p[2]:
            bolds.append((start, start + u16(p[2])))
        pos = stop + 1
    for kind, a, b in groups:
        reqs.append({'createParagraphBullets': {'range': rng(a, b, tab),
                                                'bulletPreset': BULLET if kind == 'bullet' else NUMBER}})
    for a, b in bolds:
        reqs.append({'updateTextStyle': {'range': rng(a, b, tab), 'textStyle': {'bold': True}, 'fields': 'bold'}})
    return reqs


def cell_pos(S, ncols, r, c):
    stride = 2 * ncols + 1
    return S + 3 + r * stride + 2 * c


def table_new(rows, doc, tab):
    at = tab_end(doc, tab) - 1
    ncols = max(len(r) for r in rows)
    S = at + 1
    table_end = S + 2 + len(rows) * (2 * ncols + 1)
    return [{'insertTable': {'rows': len(rows), 'columns': ncols, 'location': {'index': at, 'tabId': tab}}},
            {'updateParagraphStyle': {'range': rng(table_end, table_end + 1, tab),
                                      'paragraphStyle': {'namedStyleType': 'NORMAL_TEXT'},
                                      'fields': 'namedStyleType'}}]


def table_fill(rows, first, last, S, tab):
    ncols = max(len(r) for r in rows)
    reqs = []
    for r in range(last - 1, first - 1, -1):
        for c in range(len(rows[r]) - 1, -1, -1):
            if rows[r][c]:
                reqs.append({'insertText': {'location': {'index': cell_pos(S, ncols, r, c), 'tabId': tab},
                                            'text': rows[r][c]}})
    if first == 0:
        shift = 0
        for c, t in enumerate(rows[0]):
            n = u16(t)
            if n:
                s = cell_pos(S, ncols, 0, c) + shift
                reqs.append({'updateTextStyle': {'range': rng(s, s + n, tab), 'textStyle': {'bold': True},
                                                 'fields': 'bold'}})
            shift += n
    return reqs


def build(n, md, doc, tab):
    steps = make_steps(parse(md))
    s = steps[n - 1]
    rev = doc['revisionId']
    if s[0] == 'text':
        follows_text = n > 1 and steps[n - 2][0] == 'text'
        nxt = steps[n][0] if n < len(steps) else None
        reqs = text_step(s[1], doc, tab, follows_text, n == len(steps), nxt in ('table_all', 'table_new'))
    elif s[0] == 'table_all':
        reqs = table_new(s[1], doc, tab)
        at = tab_end(doc, tab) - 1
        reqs += table_fill(s[1], 0, len(s[1]), at + 1, tab)
    elif s[0] == 'table_new':
        reqs = table_new(s[1], doc, tab)
    else:
        reqs = table_fill(s[1], s[2], s[3], last_table_start(doc, tab), tab)
    return {'requests': reqs, 'writeControl': {'requiredRevisionId': rev}}


# ---------------------------------------------------------------- check
def tab_text(doc, tab):
    out = []
    for e in tab_body(doc, tab):
        if 'paragraph' in e:
            p = e['paragraph']
            out.append(('p', p['paragraphStyle'].get('namedStyleType'), 'bullet' in p,
                        ''.join(x.get('textRun', {}).get('content', '') for x in p['elements']).rstrip('\n'),
                        [x['textRun']['content'] for x in p['elements']
                         if x.get('textRun', {}).get('textStyle', {}).get('bold')]))
        elif 'table' in e:
            rows = []
            for r in e['table']['tableRows']:
                rows.append([''.join(''.join(x.get('textRun', {}).get('content', '') for x in q['paragraph']['elements'])
                                     for q in c['content'] if 'paragraph' in q).rstrip('\n') for c in r['tableCells']])
            out.append(('t', rows))
    return out


def check(md, doc, tab):
    want = parse(md)
    have = tab_text(doc, tab)
    problems = []
    kinds = {'title': 'TITLE', 'h2': 'HEADING_2', 'h3': 'HEADING_3', 'bullet': 'NORMAL_TEXT',
             'number': 'NORMAL_TEXT', 'normal': 'NORMAL_TEXT'}
    hi = 0
    counts = {'title': 0, 'h2': 0, 'h3': 0, 'bullet': 0, 'number': 0, 'normal': 0, 'table': 0, 'labels': 0}
    for b in want:
        # skip the empty paragraph Google adds after a table
        while hi < len(have) and have[hi][0] == 'p' and have[hi][3] == '' and hi > 0 and have[hi - 1][0] == 't':
            hi += 1
        if hi >= len(have):
            problems.append('tab ends early, missing %r' % str(b)[:80]); break
        h = have[hi]; hi += 1
        if b[0] == 'table':
            counts['table'] += 1
            if h[0] != 't' or h[1] != b[1]:
                problems.append('table differs: %r' % (b[1][0],))
            continue
        if h[0] != 'p':
            problems.append('expected paragraph, found table before %r' % para_text(b)[:60]); continue
        counts[b[1]] += 1
        if h[3] != para_text(b):
            problems.append('text differs: %r vs %r' % (para_text(b)[:60], h[3][:60]))
        if h[1] != kinds[b[1]]:
            problems.append('style %s instead of %s: %r' % (h[1], kinds[b[1]], para_text(b)[:50]))
        if (b[1] in ('bullet', 'number')) != h[2]:
            problems.append('bullet state wrong: %r' % para_text(b)[:50])
        if b[2]:
            counts['labels'] += 1
        if ''.join(h[4]) != b[2]:
            problems.append('bold text %r instead of %r' % (''.join(h[4])[:40], b[2]))
    return counts, problems


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    cmd = sys.argv[1]
    if cmd == 'steps':
        for i, s in enumerate(make_steps(parse(sys.argv[2])), 1):
            if s[0] == 'text':
                print(i, 'text', len(s[1]), 'paragraphs,', sum(len(para_text(p)) for p in s[1]), 'chars')
            elif s[0] == 'table_fill':
                print(i, 'table rows', s[2], 'to', s[3] - 1)
            else:
                print(i, s[0], len(s[1]), 'rows')
    elif cmd == 'step':
        n, md, docp, tab = int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
        doc = json.load(open(docp, encoding='utf-8'))
        doc = doc.get('content', doc) if 'tabs' not in doc else doc
        json.dump(build(n, md, doc, tab), sys.stdout, ensure_ascii=False, separators=(',', ':'))
    elif cmd == 'check':
        md, docp, tab = sys.argv[2], sys.argv[3], sys.argv[4]
        doc = json.load(open(docp, encoding='utf-8'))
        doc = doc.get('content', doc) if 'tabs' not in doc else doc
        counts, problems = check(md, doc, tab)
        print(counts)
        print('problems:', len(problems))
        for p in problems[:40]:
            print(' -', p)
    else:
        sys.exit(__doc__)
