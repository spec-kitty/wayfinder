import ast, sys, os, re, json, collections
root = sys.argv[1]
rows = []
SRC_READ = re.compile(r"(src/|\"src\"|'src'|SRC_ROOT|REPO_ROOT|repo_root|\.py['\"])")
def classify(fn, src_lines, mod_src, fpath):
    body = ast.get_source_segment(mod_src, fn) or ""
    c = set()
    n_assert = sum(isinstance(x, ast.Assert) for x in ast.walk(fn))
    calls = [x for x in ast.walk(fn) if isinstance(x, ast.Call)]
    names = []
    for x in calls:
        f = x.func
        if isinstance(f, ast.Attribute): names.append(f.attr)
        elif isinstance(f, ast.Name): names.append(f.id)
    raises = any(n in ("raises","warns","fail","xfail","skip") for n in names)
    other_checks = any(n.startswith("assert") for n in names)  # assert_called..., self.assertX
    if n_assert==0 and not raises and not other_checks:
        c.add("no_assertion")
    if re.search(r"\bast\.(parse|walk|NodeVisitor)|inspect\.getsource|tokenize\.", body): c.add("source_ast")
    if re.search(r"read_text\(|open\(", body) and re.search(r"\.py\b|src[/\"']|_SRC|SRC_|source_root|SOURCE", body): c.add("source_text_read")
    if re.search(r"assert_called|assert_not_called|call_count|mock_calls|assert_has_calls|call_args", body): c.add("mock_interaction")
    if re.search(r"assert_has_calls|mock_calls\s*==|call_args_list\s*==", body): c.add("call_order")
    if re.search(r"\b(retired|legacy|no longer|must not (exist|appear|import)|absent)\b", body, re.I) and re.search(r"not in|assert not", body): c.add("absence_check")
    if re.search(r"\._[a-z]\w*\(", body) or re.search(r"\bmonkeypatch\.setattr\([^)]*['\"]\w*\._[a-z]", body): c.add("private_access")
    if re.search(r"(import_module|__import__)\(", body) and n_assert<=1: c.add("import_check")
    if re.search(r"snapshot|golden|\.ambr|approve", body, re.I): c.add("snapshot_like")
    # getter/DTO: only attribute equality asserts on constructed object
    if n_assert>0 and all(isinstance(a.test, ast.Compare) and isinstance(a.test.left, ast.Attribute) for a in ast.walk(fn) if isinstance(a, ast.Assert)) and len(calls)<=3: c.add("dto_getter_like")
    # tautology / weak: assert True, assert x is not None only
    weak = 0
    for a in ast.walk(fn):
        if isinstance(a, ast.Assert):
            t=a.test
            if isinstance(t, ast.Constant): weak+=1
            elif isinstance(t, ast.Compare) and len(t.ops)==1 and isinstance(t.ops[0], ast.IsNot) and isinstance(t.comparators[0], ast.Constant) and t.comparators[0].value is None: weak+=1
            elif isinstance(t, ast.Call) and isinstance(t.func, ast.Name) and t.func.id in ("isinstance","callable","hasattr"): weak+=1
    if n_assert>0 and weak==n_assert: c.add("weak_assertion_only")
    return c, n_assert, (fn.end_lineno-fn.lineno+1)
for dp, dn, fns in os.walk(root):
    for f in fns:
        if not (f.startswith("test_") and f.endswith(".py")): continue
        p=os.path.join(dp,f)
        try: s=open(p,encoding="utf-8").read(); t=ast.parse(s)
        except Exception: continue
        imports_private = set()
        for node in ast.walk(t):
            if isinstance(node, ast.ImportFrom) and node.module and (node.module.startswith(("specify_cli","charter","kernel","runtime","mission_runtime","glossary"))):
                for a in node.names:
                    if a.name.startswith("_") and not a.name.startswith("__"): imports_private.add(a.name)
        for node in ast.walk(t):
            if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)) and node.name.startswith("test"):
                c,n,ln=classify(node,None,s,p)
                body = ast.get_source_segment(s,node) or ""
                if any(re.search(r"\b"+re.escape(x)+r"\b", body) for x in imports_private): c.add("private_import_used")
                rel=os.path.relpath(p,root)
                rows.append({"file":rel,"top":rel.split("/")[1] if "/" in rel else "", "test":node.name,"line":node.lineno,"cats":sorted(c),"n_assert":n,"loc":ln})
json.dump(rows, open(sys.argv[2],"w"))
print(len(rows))
