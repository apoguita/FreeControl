#!/usr/bin/env python3
"""Builds docs/api/: a Markdown reference of the Blizzard Lua API as it exists on WoW Forever.

    python tools/make_api_docs.py            # download what is missing, then write docs/api/
    python tools/make_api_docs.py --offline  # use only what is already in the cache

Three pinned sources are combined:

* wowless (Forever product data): which functions, events and CVars the client actually has.
* Blizzard's generated API documentation (Gethe/wow-ui-source): descriptions, argument and
  return types, and flags such as HasRestrictions or SecretArguments.
* Blizzard_RestrictedAddOnEnvironment (same wow-ui-source revision): what secure snippets
  may call.

Downloads go to tools/.api_cache/ and are treated as data only. The Blizzard .lua files are
read by a small Lua table-literal parser written here; nothing downloaded is ever executed.
Needs Python 3 and PyYAML.
"""
import argparse
import concurrent.futures
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "tools", ".api_cache")
OUT = os.path.join(ROOT, "docs", "api")

WOWLESS_REPO = "wowless/wowless"
WOWLESS_REV = "c16e98ff75e83871553765dea4ab7674f161696d"
WOWLESS_DIR = "data/products/wowf"
WOWLESS_FILES = ["apis.yaml", "events.yaml", "cvars.yaml"]

UI_REPO = "Gethe/wow-ui-source"
UI_REV = "aff0d8cd53bf4d9ef1c1dd2786b94461a276fb16"
DOC_DIR = "Interface/AddOns/Blizzard_APIDocumentationGenerated"
RESTRICTED_DIR = "Interface/AddOns/Blizzard_RestrictedAddOnEnvironment"
RESTRICTED_FILES = ["RestrictedEnvironment.lua", "RestrictedFrames.lua", "RestrictedExecution.lua"]

USER_AGENT = "make_api_docs.py"
PAGE_BUDGET = 400_000  # split pages above this many characters (GitHub renders big Markdown slowly)


def raw_url(repo, rev, path):
    return f"https://raw.githubusercontent.com/{repo}/{rev}/{path}"


def tree_url(repo, rev):
    return f"https://api.github.com/repos/{repo}/git/trees/{rev}?recursive=1"


def blob_url(repo, rev, path):
    return f"https://github.com/{repo}/blob/{rev}/{path}"


# --------------------------------------------------------------------------------------------
# Downloading


def cache_path(*parts):
    return os.path.join(CACHE, *parts)


def fetch(url, dest, offline):
    """Download url to dest unless it is already cached. Pinned revisions never change."""
    if os.path.exists(dest):
        return dest
    if offline:
        raise SystemExit(f"--offline: {dest} is not cached")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    headers = {"User-Agent": USER_AGENT}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
            break
        except (urllib.error.URLError, ConnectionError, TimeoutError) as e:
            if attempt == 4 or getattr(e, "code", None) == 404:
                raise SystemExit(f"download failed: {url}: {e}")
            time.sleep(2 ** attempt)
    tmp = dest + ".part"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, dest)
    return dest


def fetch_all(offline):
    wl = {}
    for name in WOWLESS_FILES:
        wl[name] = fetch(raw_url(WOWLESS_REPO, WOWLESS_REV, f"{WOWLESS_DIR}/{name}"),
                         cache_path("wowless", WOWLESS_REV, name), offline)

    tree_file = fetch(tree_url(UI_REPO, UI_REV), cache_path("wow-ui-source", UI_REV, "tree.json"), offline)
    with open(tree_file, encoding="utf-8") as f:
        tree = json.load(f)
    if tree.get("truncated"):
        raise SystemExit("GitHub returned a truncated tree; cannot list the documentation files")
    doc_paths = sorted(e["path"] for e in tree["tree"]
                       if e["type"] == "blob" and e["path"].startswith(DOC_DIR + "/")
                       and e["path"].endswith(".lua"))
    if not doc_paths:
        raise SystemExit(f"No .lua files under {DOC_DIR} in the tree")

    def get(path):
        return fetch(raw_url(UI_REPO, UI_REV, path), cache_path("wow-ui-source", UI_REV, *path.split("/")), offline)

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        docs = list(pool.map(get, doc_paths))
        restricted = list(pool.map(get, [f"{RESTRICTED_DIR}/{n}" for n in RESTRICTED_FILES]))
    return wl, docs, dict(zip(RESTRICTED_FILES, restricted))


# --------------------------------------------------------------------------------------------
# A Lua table-literal reader. It understands only constructors, strings, numbers, booleans,
# nil, dotted names and +-*/ between them (both kept as text, never evaluated); anything else
# is an error.

_TOKEN = re.compile(r"""
    (?P<ws>\s+)
  | (?P<comment>--\[(?P<ceq>=*)\[.*?\](?P=ceq)\]|--[^\n]*)
  | (?P<lstr>\[(?P<leq>=*)\[.*?\](?P=leq)\])
  | (?P<str>"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')
  | (?P<num>0[xX][0-9a-fA-F]+|(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)
  | (?P<name>[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*)
  | (?P<op>[{}\[\]=,;()\-:+*/])
""", re.S | re.X)

_ESC = {"n": "\n", "t": "\t", "r": "\r", "a": "\a", "b": "\b", "f": "\f", "v": "\v",
        "\\": "\\", '"': '"', "'": "'", "\n": "\n"}


class LuaName(str):
    """A bare (possibly dotted) identifier used as a value, e.g. Enum.Foo.Bar. Kept as text."""


def _unescape(body):
    out, i = [], 0
    while i < len(body):
        c = body[i]
        if c != "\\":
            out.append(c)
            i += 1
            continue
        n = body[i + 1]
        if n in _ESC:
            out.append(_ESC[n])
            i += 2
        elif n.isdigit():
            m = re.match(r"\d{1,3}", body[i + 1:])
            out.append(chr(int(m.group())))
            i += 1 + len(m.group())
        else:
            out.append(n)
            i += 2
    return "".join(out)


def lua_tokens(text):
    pos, toks = 0, []
    while pos < len(text):
        m = _TOKEN.match(text, pos)
        if not m:
            raise ValueError(f"unexpected character {text[pos]!r} at offset {pos}")
        pos = m.end()
        if m.group("ws") is not None or m.group("comment") is not None:
            continue
        if m.group("lstr") is not None:
            s = m.group("lstr")
            eq = len(m.group("leq"))
            s = s[2 + eq:-(2 + eq)]
            toks.append(("str", s[1:] if s.startswith("\n") else s))
        elif m.group("str") is not None:
            toks.append(("str", _unescape(m.group("str")[1:-1])))
        elif m.group("num") is not None:
            t = m.group("num")
            toks.append(("num", int(t, 16) if t[:2] in ("0x", "0X") else (float(t) if re.search(r"[.eE]", t) else int(t))))
        elif m.group("name") is not None:
            toks.append(("name", m.group("name")))
        else:
            toks.append(("op", m.group("op")))
    return toks


class LuaReader:
    def __init__(self, toks):
        self.toks, self.i = toks, 0

    def peek(self, k=0):
        j = self.i + k
        return self.toks[j] if j < len(self.toks) else (None, None)

    def take(self, kind=None, value=None):
        t = self.peek()
        if (kind and t[0] != kind) or (value is not None and t[1] != value):
            raise ValueError(f"expected {value or kind}, got {t!r} at token {self.i}")
        self.i += 1
        return t

    def value(self):
        v = self.primary()
        if self.peek()[0] == "op" and self.peek()[1] in "+-*/":
            parts = [str(v)]
            while self.peek()[0] == "op" and self.peek()[1] in "+-*/":
                parts.append(self.take()[1])
                parts.append(str(self.primary()))
            return LuaName(" ".join(parts))
        return v

    def primary(self):
        kind, v = self.peek()
        if kind == "op" and v == "{":
            return self.table()
        if kind == "op" and v == "-":
            self.take()
            return -self.take("num")[1]
        if kind in ("str", "num"):
            self.take()
            return v
        if kind == "name":
            self.take()
            return {"true": True, "false": False, "nil": None}.get(v, LuaName(v))
        raise ValueError(f"unsupported value {self.peek()!r} at token {self.i}")

    def table(self):
        """Returns a dict for keyed tables, a list for pure array tables."""
        self.take("op", "{")
        keyed, arr = {}, []
        while not (self.peek()[0] == "op" and self.peek()[1] == "}"):
            kind, v = self.peek()
            if kind == "name" and "." not in v and self.peek(1) == ("op", "="):
                self.i += 2
                keyed[v] = self.value()
            elif kind == "op" and v == "[":
                self.take()
                k = self.value()
                self.take("op", "]")
                self.take("op", "=")
                keyed[k] = self.value()
            else:
                arr.append(self.value())
            if self.peek()[0] == "op" and self.peek()[1] in (",", ";"):
                self.take()
        self.take("op", "}")
        if keyed and arr:
            for n, x in enumerate(arr, 1):
                keyed[n] = x
            return keyed
        return arr if arr or not keyed else keyed


def parse_doc_file(path):
    """A *Documentation.lua file is `local X = { ... };` followed by a registration call."""
    with open(path, encoding="utf-8-sig") as f:
        text = f.read()
    toks = lua_tokens(text)
    r = LuaReader(toks)
    r.take("name", "local")
    r.take("name")
    r.take("op", "=")
    return r.table()


# --------------------------------------------------------------------------------------------
# YAML: YAML 1.1 would read `name: on` as a boolean, so only true/false count as booleans here.


class _StrictBoolLoader(yaml.SafeLoader):
    pass


_StrictBoolLoader.yaml_implicit_resolvers = {
    k: [r for r in v if r[0] != "tag:yaml.org,2002:bool"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
_StrictBoolLoader.add_implicit_resolver(
    "tag:yaml.org,2002:bool", re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"), list("tTfF"))


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.load(f, Loader=_StrictBoolLoader) or {}


# --------------------------------------------------------------------------------------------
# Blizzard documentation model

FUNC_BASE_KEYS = {"Name", "Type", "Arguments", "Returns", "Documentation", "Namespace"}
EVENT_BASE_KEYS = {"Name", "Type", "LiteralName", "Payload", "Documentation"}
FIELD_BASE_KEYS = {"Name", "Type", "Nilable", "InnerType", "KeyType", "Mixin", "Default", "Documentation",
                   "EnumValue", "Value"}


class Blizzard:
    def __init__(self, doc_paths):
        self.systems = []      # every parsed table, with "_file" added
        self.funcs = {}        # full name -> (system, function)
        self.events = {}       # LiteralName -> (system, event)
        self.tables = {}       # bare type name -> (system, table)
        self.predicates = {}   # flag name -> (file, predicate)
        self.objects = []      # ScriptObject systems (widget / userdata methods)
        self.dupes = []
        self.failed = []
        for path in doc_paths:
            fname = os.path.basename(path)
            try:
                d = parse_doc_file(path)
            except (ValueError, IndexError) as e:
                self.failed.append((fname, str(e)))
                continue
            if not isinstance(d, dict):
                self.failed.append((fname, "top level is not a keyed table"))
                continue
            d["_file"] = fname
            self.systems.append(d)
            for p in d.get("Predicates") or []:
                self.predicates.setdefault(p["Name"], (fname, p))
            for t in d.get("Tables") or []:
                if t["Name"] in self.tables:
                    self.dupes.append(("type", t["Name"], fname))
                else:
                    self.tables[t["Name"]] = (d, t)
            if d.get("Type") == "ScriptObject":
                self.objects.append(d)
                continue
            for f in d.get("Functions") or []:
                ns = f.get("Namespace", d.get("Namespace")) or ""
                full = f"{ns}.{f['Name']}" if ns else f["Name"]
                if full in self.funcs:
                    self.dupes.append(("function", full, fname))
                else:
                    self.funcs[full] = (d, f)
            for e in d.get("Events") or []:
                self.events.setdefault(e["LiteralName"], (d, e))


def doc_text(doc):
    if not doc:
        return ""
    if isinstance(doc, str):
        return doc
    return " ".join(str(x) for x in doc)


def sys_label(system):
    return system.get("Name") or system["_file"]


def doc_file_link(system):
    return blob_url(UI_REPO, UI_REV, f"{DOC_DIR}/{system['_file']}")


# --------------------------------------------------------------------------------------------
# Markdown helpers

def esc(text):
    """Escape text for a Markdown paragraph or table cell."""
    text = str(text).replace("\r", "")
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|")
    return re.sub(r"\s*\n\s*", " ", text).strip()


def code(text):
    text = str(text).replace("|", "\\|").replace("`", "'")
    return f"`{text}`"


def gh_slug(text):
    s = text.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


PH = "\x00"  # ref() writes \0ident\x01text\0; Site.render turns it into a link once all pages are laid out


def ref(ident, text):
    return f"{PH}{ident}\x01{text}{PH}"


class Section:
    def __init__(self, ident, heading, body, level=3):
        self.ident, self.heading, self.body, self.level = ident, heading, body, level

    def size(self):
        return len(self.heading) + len(self.body) + 8


class Page:
    def __init__(self, file, title):
        self.file, self.title = file, title
        self.blocks = []   # str or Section

    def add(self, block):
        self.blocks.append(block)

    def size(self):
        return sum(b.size() if isinstance(b, Section) else len(b) for b in self.blocks)


def chunk_items(items, budget):
    """items: [(key, size)]; greedy split into lists whose total size stays under budget."""
    chunks, cur, cur_size = [], [], 0
    for key, size in items:
        if cur and cur_size + size > budget:
            chunks.append(cur)
            cur, cur_size = [], 0
        cur.append(key)
        cur_size += size
    if cur:
        chunks.append(cur)
    return chunks


class Site:
    def __init__(self):
        self.pages = []
        self.anchors = {}  # ident -> (file, slug)

    def page(self, file, title):
        p = Page(file, title)
        self.pages.append(p)
        return p

    def render(self):
        texts = {}
        for p in self.pages:
            out, used = [], Counter()
            for b in p.blocks:
                if isinstance(b, Section):
                    base = gh_slug(b.heading)
                    slug = f"{base}-{used[base]}" if used[base] else base
                    used[base] += 1
                    if b.ident:
                        self.anchors.setdefault(b.ident, (p.file, slug))
                    out.append(f"{'#' * b.level} {b.heading}\n\n{b.body.rstrip()}\n\n")
                else:
                    out.append(b)
            texts[p.file] = "".join(out)

        def link(m, file):
            ident, text = m.group(1), m.group(2)
            target = self.anchors.get(ident)
            if not target:
                return text
            tfile, slug = target
            if not slug:
                return f"[{text}]({tfile})"
            return f"[{text}]({'' if tfile == file else tfile}#{slug})"

        pat = re.compile(PH + r"([^\x01\x00]*)\x01([^\x00]*)" + PH)
        return {f: pat.sub(lambda m, f=f: link(m, f), t) for f, t in texts.items()}


# --------------------------------------------------------------------------------------------
# Types and signatures

def type_ident(name):
    return "type:" + name


def fn_ident(name):
    return "fn:" + name


def ev_ident(name):
    return "event:" + name


class Types:
    def __init__(self, bz):
        self.bz = bz

    def bare(self, name):
        name = str(name)
        if name in self.bz.tables:
            return name
        tail = name.rsplit(".", 1)[-1]
        return tail if tail in self.bz.tables else None

    def link(self, name):
        b = self.bare(name)
        label = code(name)
        return ref(type_ident(b), label) if b else label

    def blizzard(self, a):
        t = a.get("Type", "?")
        if a.get("InnerType") and a.get("KeyType"):
            s = f"{self.link(t)}&lt;{self.link(a['KeyType'])}, {self.link(a['InnerType'])}&gt;"
        elif a.get("InnerType"):
            s = f"{self.link(t)}&lt;{self.link(a['InnerType'])}&gt;"
        else:
            s = self.link(t)
        if a.get("Mixin"):
            s += f" ({code(a['Mixin'])})"
        return s

    def wowless(self, t):
        if t is None:
            return "?"
        if isinstance(t, str):
            return self.link(t)
        if isinstance(t, dict) and len(t) == 1:
            (k, v), = t.items()
            if k == "structure":
                return self.link(v)
            if k == "enum":
                b = self.bare(v)
                label = code(f"Enum.{v}")
                return ref(type_ident(b), label) if b else label
            if k == "arrayof":
                return f"{self.wowless(v)}[]"
            if k in ("uiobject", "luaobject"):
                return f"{code(v)} ({k})"
        return code(json.dumps(t, sort_keys=True))


def lua_literal(v):
    if v is True:
        return "true"
    if v is False:
        return "false"
    if v is None:
        return "nil"
    if isinstance(v, str) and not isinstance(v, LuaName):
        return json.dumps(v)
    return str(v)


def blizzard_arg_notes(a, is_return):
    notes = []
    if a.get("Nilable"):
        notes.append("nilable" if is_return else "optional")
    if "Default" in a:
        notes.append("default " + code(lua_literal(a["Default"])))
    for k, v in a.items():
        if k in FIELD_BASE_KEYS or k == "StrideIndex":
            continue
        notes.append(code(k) if v is True else code(f"{k}={v}"))
    if "StrideIndex" in a:
        notes.append(f"repeats (stride index {a['StrideIndex']})")
    if a.get("Documentation"):
        notes.append(esc(doc_text(a["Documentation"])))
    return "; ".join(notes)


def wowless_arg_notes(a, is_return):
    notes = []
    if a.get("nilable"):
        notes.append("nilable" if is_return else "optional")
    if "default" in a:
        notes.append("default " + code(lua_literal(a["default"])))
    return "; ".join(notes)


def sig_names(args, nilable_key, name_key, stride, unnamed="arg"):
    out = []
    for i, a in enumerate(args or [], 1):
        n = str(a.get(name_key) or f"{unnamed}{i}")
        out.append(n + ("?" if a.get(nilable_key) else ""))
    if stride:
        out.append("...")
    return out


def arg_table(title, rows):
    if not rows:
        return ""
    lines = [f"| {title} | Type | Notes |", "|---|---|---|"]
    lines += [f"| {code(n)} | {t} | {notes} |" for n, t, notes in rows]
    return "\n".join(lines) + "\n\n"


def flag_text(k, v):
    if v is True:
        return code(k)
    if isinstance(v, list):
        parts = []
        for x in v:
            if isinstance(x, dict):
                parts.append(", ".join(f"{a}: {b}" for a, b in x.items()))
            else:
                parts.append(str(x))
        return code(f"{k}=[{'; '.join(parts)}]")
    return code(f"{k}={lua_literal(v) if isinstance(v, bool) else v}")


WOWLESS_FLAG_KEYS = ["protected", "secureonly", "platform", "mayreturnnothing", "instride", "outstride"]
WOWLESS_EVENT_FLAG_KEYS = ["callback", "noscript", "restricted", "stride"]


def render_function(full, bfun, wfun, types, system=None):
    """Body for one function. bfun: Blizzard's entry or None. wfun: wowless entry (None or {} when it has no data)."""
    body = []
    w = wfun or {}
    if bfun:
        args, rets = bfun.get("Arguments") or [], bfun.get("Returns") or []
        a_names = sig_names(args, "Nilable", "Name", any("StrideIndex" in a for a in args))
        r_names = sig_names(rets, "Nilable", "Name", any("StrideIndex" in a for a in rets))
    elif "inputs" in w or "outputs" in w:
        args, rets = w.get("inputs") or [], w.get("outputs") or []
        a_names = sig_names(args, "nilable", "name", w.get("instride"))
        r_names = sig_names(rets, "nilable", "name", w.get("outstride"), "ret")
    else:
        args = rets = None
    if args is not None:
        lhs = f"{', '.join(r_names)} = " if r_names else ""
        body.append(f"```lua\n{lhs}{full}({', '.join(a_names)})\n```\n\n")
    else:
        body.append(f"```lua\n{full}(...)\n```\n\n_Signature unknown: neither Blizzard's docs nor wowless describe it._\n\n")

    if bfun and bfun.get("Documentation"):
        body.append(esc(doc_text(bfun["Documentation"])) + "\n\n")

    if bfun:
        body.append(arg_table("Argument", [(a["Name"], types.blizzard(a), blizzard_arg_notes(a, False)) for a in args]))
        body.append(arg_table("Returns", [(a["Name"], types.blizzard(a), blizzard_arg_notes(a, True)) for a in rets]))
        # Point out where Forever's own signature (as wowless records it) disagrees with Blizzard's.
        if "inputs" in w:
            wn = [str(a.get("name") or "?") for a in w.get("inputs") or []]
            if wn != [a["Name"] for a in args]:
                body.append(f"> Forever's argument list per wowless differs: `({', '.join(wn)})`\n\n")
    elif args is not None:
        body.append(arg_table("Argument", [(a.get("name") or f"arg{i}", types.wowless(a.get("type")), wowless_arg_notes(a, False))
                                           for i, a in enumerate(args, 1)]))
        body.append(arg_table("Returns", [(a.get("name") or f"ret{i}", types.wowless(a.get("type")), wowless_arg_notes(a, True))
                                          for i, a in enumerate(rets, 1)]))

    meta = []
    if bfun:
        flags = [flag_text(k, v) for k, v in bfun.items() if k not in FUNC_BASE_KEYS]
        if flags:
            meta.append("Flags: " + " ".join(flags))
    else:
        meta.append("**Not in Blizzard's docs**")
    wflags = [flag_text(k, w[k]) for k in WOWLESS_FLAG_KEYS
              if w.get(k) and not (k == "mayreturnnothing" and bfun and bfun.get("MayReturnNothing"))]
    if wflags:
        meta.append("Forever (wowless): " + " ".join(wflags))
    if system is not None:
        meta.append(f"System: [{sys_label(system)}]({doc_file_link(system)})")
    if meta:
        body.append(" · ".join(meta) + "\n")
    return "".join(body)


def type_heading(t):
    if t.get("Type") == "Enumeration":
        return f"Enum.{t['Name']}"
    if t.get("Type") == "Constants":
        return f"Constants.{t['Name']}"
    return t["Name"]


def render_table_type(t, system, types):
    """Body for an Enumeration / Structure / Constants / CallbackType."""
    kind = t.get("Type", "?")
    out = [f"{kind} · from [{sys_label(system)}]({doc_file_link(system)})\n\n"]
    if t.get("Documentation"):
        out.append(esc(doc_text(t["Documentation"])) + "\n\n")
    if kind == "Enumeration":
        rows = ["| Name | Value | Notes |", "|---|---|---|"]
        for f in t.get("Fields") or []:
            rows.append(f"| {code(f['Name'])} | {code(f.get('EnumValue'))} | {esc(doc_text(f.get('Documentation')))} |")
        out.append("\n".join(rows) + "\n\n")
        if "NumValues" in t:
            out.append(f"NumValues {t['NumValues']}, MinValue {t['MinValue']}, MaxValue {t['MaxValue']}\n")
    elif kind == "Constants":
        rows = ["| Name | Type | Value |", "|---|---|---|"]
        for f in t.get("Values") or []:
            rows.append(f"| {code(f['Name'])} | {types.link(f.get('Type'))} | {code(lua_literal(f.get('Value')))} |")
        out.append("\n".join(rows) + "\n\n")
    else:
        if t.get("Fields"):
            out.append(arg_table("Field", [(f["Name"], types.blizzard(f), blizzard_arg_notes(f, True)) for f in t["Fields"]]))
        if t.get("Arguments"):
            out.append(arg_table("Argument", [(f["Name"], types.blizzard(f), blizzard_arg_notes(f, False)) for f in t["Arguments"]]))
        if t.get("Returns"):
            out.append(arg_table("Returns", [(f["Name"], types.blizzard(f), blizzard_arg_notes(f, True)) for f in t["Returns"]]))
    return "".join(out)


def render_event(name, bentry, wev, types, ns_pages):
    w = wev or {}
    system, bev = bentry if bentry else (None, None)
    out = []
    if bev:
        payload = bev.get("Payload") or []
        names = sig_names(payload, "Nilable", "Name", any("StrideIndex" in a for a in payload))
    else:
        payload = w.get("payload") or []
        names = sig_names(payload, "nilable", "name", w.get("stride"))
    out.append(f"`{name}`" + (f": `{', '.join(names)}`" if names else " (no payload)") + "\n\n")
    if bev and bev.get("Documentation"):
        out.append(esc(doc_text(bev["Documentation"])) + "\n\n")
    if bev:
        out.append(arg_table("Payload", [(a["Name"], types.blizzard(a), blizzard_arg_notes(a, True)) for a in payload]))
    else:
        out.append(arg_table("Payload", [(a.get("name") or f"arg{i}", types.wowless(a.get("type")), wowless_arg_notes(a, True))
                                         for i, a in enumerate(payload, 1)]))
    meta = []
    if bev:
        flags = [flag_text(k, v) for k, v in bev.items() if k not in EVENT_BASE_KEYS]
        if flags:
            meta.append("Flags: " + " ".join(flags))
    else:
        meta.append("**Not in Blizzard's docs**")
    wflags = [flag_text(k, w[k]) for k in WOWLESS_EVENT_FLAG_KEYS if w.get(k)]
    if wflags:
        meta.append("Forever (wowless): " + " ".join(wflags))
    if system is not None:
        ns = system.get("Namespace")
        label = f"[{sys_label(system)}]({doc_file_link(system)})"
        if ns and ns in ns_pages:
            label += f" ({ref('ns:' + ns, ns)})"
        meta.append("System: " + label)
    if meta:
        out.append(" · ".join(meta) + "\n")
    return "".join(out)


# --------------------------------------------------------------------------------------------
# Pages

LUA_LIBRARIES = {"bit", "coroutine", "math", "string", "table", "os", "debug", "utf8"}

NAV = "[API index](README.md)"


def ns_of(full):
    return full.rsplit(".", 1)[0] if "." in full else ""


def add_chunked(site, base, title, intro, blocks, nav_extra=""):
    """Lay out blocks (str or Section) on base.md, or base.md + base-2.md ... when too big.
    Returns [(file, first_heading, last_heading)]."""
    sized = [(i, b.size() if isinstance(b, Section) else len(b)) for i, b in enumerate(blocks)]
    budget = PAGE_BUDGET - len(intro)
    chunks = chunk_items(sized, budget) or [[]]
    files = [f"{base}.md" if n == 0 else f"{base}-{n + 1}.md" for n in range(len(chunks))]
    result = []
    for n, idxs in enumerate(chunks):
        heads = [blocks[i].heading for i in idxs if isinstance(blocks[i], Section)]
        part = f" (part {n + 1} of {len(chunks)})" if len(chunks) > 1 else ""
        p = site.page(files[n], title + part)
        links = [NAV] + ([nav_extra] if nav_extra else [])
        if len(chunks) > 1:
            links.append("Parts: " + " · ".join(
                (f"**{k + 1}**" if k == n else f"[{k + 1}]({files[k]})") for k in range(len(chunks))))
        p.add(f"# {title}{part}\n\n" + " · ".join(links) + "\n\n")
        if n == 0:
            p.add(intro)
        for i in idxs:
            p.add(blocks[i])
        result.append((files[n], heads[0] if heads else "", heads[-1] if heads else ""))
    return result


def contents_line(names, ident_fn, label_fn=lambda n: n):
    return " · ".join(ref(ident_fn(n), code(label_fn(n))) for n in names) + "\n\n"


def build_function_pages(site, bz, apis, events, types):
    by_ns = defaultdict(list)
    for full in apis:
        by_ns[ns_of(full)].append(full)
    systems_by_ns = defaultdict(list)
    for s in bz.systems:
        if s.get("Type") == "System" and s.get("Namespace"):
            systems_by_ns[s["Namespace"]].append(s)
    events_by_system = defaultdict(list)
    for name, (s, _) in bz.events.items():
        if name in events:
            events_by_system[id(s)].append(name)

    placed_types = set()
    index = []  # (namespace, [(file, first, last)], total, documented)
    ns_pages = set(by_ns) - {""}

    for ns in sorted(by_ns, key=lambda n: (n == "", n.lower())):
        names = sorted(by_ns[ns], key=str.lower)
        documented = sum(1 for n in names if n in bz.funcs)
        blocks = []
        fsecs = []
        for full in names:
            system, bfun = bz.funcs.get(full, (None, None))
            body = render_function(full, bfun, apis[full], types, system if ns == "" else None)
            fsecs.append(Section(fn_ident(full), full, body))
        if ns == "":
            # Global functions: alphabetical, split across numbered pages.
            intro = (f"Global functions on WoW Forever: {len(names)}, of which {documented} are in Blizzard's docs. "
                     "Each entry names the Blizzard system that documents it.\n\n")
            parts = add_chunked(site, "globals", "Global functions", intro, fsecs)
            index.append(("(global functions)", parts, len(names), documented))
            continue

        systems = systems_by_ns.get(ns, [])
        intro = []
        kind = "Lua standard library (as exposed by the client)" if ns in LUA_LIBRARIES else "Namespace"
        intro.append(f"{kind} · {len(names)} functions on WoW Forever, {documented} documented by Blizzard")
        missing = sorted(f for f in bz.funcs if ns_of(f) == ns and f not in apis)
        if missing:
            intro.append(f" · {len(missing)} documented by Blizzard but absent on Forever: "
                         + ", ".join(code(m.rsplit('.', 1)[-1]) for m in missing))
        intro.append("\n\n")
        for s in systems:
            line = f"Blizzard system [{sys_label(s)}]({doc_file_link(s)})"
            if s.get("Environment") and s["Environment"] != "All":
                line += f" · Environment {code(s['Environment'])}"
            if s.get("Documentation"):
                line += ": " + esc(doc_text(s["Documentation"]))
            intro.append(line + "\n\n")
        intro.append("**Functions:** " + contents_line(names, fn_ident, lambda n: n.rsplit(".", 1)[-1]))
        evs = sorted(e for s in systems for e in events_by_system.get(id(s), []))
        if evs:
            intro.append("**Events:** " + contents_line(evs, ev_ident))
        blocks.append("## Functions\n\n")
        blocks += fsecs
        tsecs = []
        for s in systems:
            for t in s.get("Tables") or []:
                if bz.tables.get(t["Name"], (None, None))[1] is t:
                    placed_types.add(t["Name"])
                    tsecs.append(Section(type_ident(t["Name"]), type_heading(t), render_table_type(t, s, types)))
        if tsecs:
            tsecs.sort(key=lambda x: x.heading.lower())
            intro.append("**Types:** " + " · ".join(ref(x.ident, code(x.heading)) for x in tsecs) + "\n\n")
            blocks.append("## Types\n\n")
            blocks += tsecs
        parts = add_chunked(site, ns, ns, "".join(intro), blocks)
        site.anchors["ns:" + ns] = (parts[0][0], "")
        index.append((ns, parts, len(names), documented))
    return index, placed_types, ns_pages


def build_event_pages(site, bz, events, types, ns_pages):
    names = sorted(events, key=str.lower)
    secs = [Section(ev_ident(n), n, render_event(n, bz.events.get(n), events[n], types, ns_pages)) for n in names]
    documented = sum(1 for n in names if n in bz.events)
    intro = (f"Events that exist on WoW Forever: {len(names)}, of which {documented} are in Blizzard's docs. "
             "Payloads come from Blizzard's docs where available, otherwise from wowless.\n\n")
    total = sum(s.size() for s in secs) + len(intro)
    if total <= PAGE_BUDGET:
        return add_chunked(site, "events", "Events", intro, secs), documented
    # Too big for one page: events.md is an index, the events themselves go on numbered pages.
    sized = [(i, s.size()) for i, s in enumerate(secs)]
    chunks = chunk_items(sized, PAGE_BUDGET)
    idx = site.page("events.md", "Events")
    lines = [f"# Events\n\n{NAV}\n\n{intro}| Page | Events |\n|---|---|\n"]
    parts = []
    for n, ch in enumerate(chunks, 1):
        file = f"events-{n}.md"
        first, last = secs[ch[0]].heading, secs[ch[-1]].heading
        p = site.page(file, f"Events {first} to {last}")
        p.add(f"# Events: {first} to {last}\n\n{NAV} · [All events](events.md)\n\n")
        for i in ch:
            p.add(secs[i])
        lines.append(f"| [{code(first)} to {code(last)}]({file}) | {len(ch)} |\n")
        parts.append((file, first, last))
    idx.add("".join(lines) + "\n")
    return parts, documented


def build_types_pages(site, bz, types, placed):
    secs = []
    for name, (s, t) in bz.tables.items():
        if name in placed:
            continue
        secs.append(Section(type_ident(name), type_heading(t), render_table_type(t, s, types)))
    secs.sort(key=lambda x: x.heading.lower())
    intro = ("Enumerations, structures, constants and callback types from Blizzard's docs that do not belong "
             "to a namespace page (shared tables, and those of global-function systems). Types used only "
             "by functions Forever lacks are included too: these come from Blizzard's docs, not from Forever.\n\n")
    return add_chunked(site, "types", "Shared types", intro, secs)


def build_object_pages(site, bz, types):
    blocks = []
    count = 0
    for s in sorted(bz.objects, key=lambda x: sys_label(x).lower()):
        head = f"[{sys_label(s)}]({doc_file_link(s)})"
        extra = []
        if s.get("ObjectType"):
            extra.append(f"ObjectType {code(s['ObjectType'])}")
        if s.get("Environment") and s["Environment"] != "All":
            extra.append(f"Environment {code(s['Environment'])}")
        text = f"Source: {head}" + (" · " + " · ".join(extra) if extra else "") + "\n\n"
        if s.get("Documentation"):
            text += esc(doc_text(s["Documentation"])) + "\n\n"
        blocks.append(Section(None, sys_label(s), text, level=2))
        for f in sorted(s.get("Functions") or [], key=lambda f: f["Name"].lower()):
            full = f"{sys_label(s)}:{f['Name']}"
            blocks.append(Section(fn_ident(full), full, render_function(full, f, None, types)))
            count += 1
    intro = ("Methods of widgets (frames, textures, ...) and other script objects, from Blizzard's docs. "
             "**Not checked against Forever:** wowless's Forever function list covers global and namespaced "
             "functions only, so treat this page as a guide and test a method in game before relying on it. "
             "The 'Not in Blizzard's docs' note does not apply here.\n\n")
    return add_chunked(site, "widgets", "Widget and object methods (Blizzard docs, unverified on Forever)",
                       intro, blocks), count


def build_cvars_page(site, cvars):
    rows = ["| CVar | Default | Scope | Flags |", "|---|---|---|---|"]
    flagged = Counter()
    for name in sorted(cvars, key=str.lower):
        c = cvars[name] or {}
        scope = ", ".join(k for k in ("account", "character") if c.get(k))
        flags = [k for k in c if k not in ("default", "account", "character") and c[k]]
        flagged.update(flags)
        default = c.get("default")
        rows.append(f"| {code(name)} | {code(default) if default not in (None, '') else '(empty)' if default == '' else ''} "
                    f"| {scope} | {' '.join(code(f) for f in flags)} |")
    intro = (f"# CVars\n\n{NAV}\n\nConsole variables that exist on WoW Forever, from wowless: {len(cvars)}. "
             "Names are as wowless lists them (lower case; the client matches CVar names without regard to case). "
             "Blizzard's generated docs do not describe individual CVars.\n\n"
             "* **Scope** `account` / `character`: wowless records the value as saved per account or per character; "
             "CVars with neither are normally kept per machine in Config.wtf.\n"
             "* **Flags**: " + ", ".join(f"{code(k)} ({v})" for k, v in sorted(flagged.items())) +
             ". These are wowless's own fields with no definition in the source data; the names suggest "
             "`secure` = cannot be changed by tainted code (in combat or at all), `locked` and `readonly` = "
             "not settable by addons. Test before relying on that.\n\n")
    p = site.page("cvars.md", "CVars")
    p.add(intro + "\n".join(rows) + "\n")
    return len(cvars), flagged


# --------------------------------------------------------------------------------------------
# Secure snippets (Blizzard_RestrictedAddOnEnvironment)

def _block(text, start_pattern):
    m = re.search(start_pattern + r"\s*=\s*\{(.*?)\n\}", text, re.S)
    return m.group(1) if m else ""


def _lua_functions(text, prefix_pattern):
    """Yields (name, params, body, line) for `function <prefix>Name(params) ... end` at column 0."""
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        m = re.match(r"function " + prefix_pattern + r"(\w+)\(([^)]*)\)", lines[i])
        if m:
            start = i
            while i < len(lines) and lines[i] != "end":
                i += 1
            yield m.group(1), m.group(2).strip(), "\n".join(lines[start:i + 1]), start + 1
        i += 1


CALL_RE = re.compile(r"(?<![\w.:])((?:C_\w+\.)?[A-Z]\w+)\s*\(")
NOT_API = {"GetFrameHandleFrame", "ScrubOutboundValues", "ScrubInboundValues", "LOCAL_CHECK_Frame",
           "LOCAL_CHECK_Button", "GetHandleFrame", "GetUnprotectedHandleFrame", "FrameHandleMapper",
           "FrameHandleInserter", "CheckUnderMouse", "RF_CheckUnderMouse", "ChildUpdate_Helper",
           "SoftError", "CallMethod_inner", "GetPossiblyForbiddenHandleFrame", "CheckForbidden",
           "GetValidatedFrameHandle", "ShouldAllowAccessToFrame", "GetManagedEnvironment",
           "CallRestrictedClosure", "GetFrameHandle", "IsFrameHandle", "AddReferencedFrame",
           "PropagateForbiddenToReferencedFrames", "SecureButton_GetModifiedAttribute"}


def api_mark(name, apis):
    if name in apis:
        return ref(fn_ident(name), code(name))
    return f"{code(name)} (**not on Forever**)"


def build_secure_page(site, rpaths, apis):
    texts = {}
    for name, path in rpaths.items():
        with open(path, encoding="utf-8-sig") as f:
            texts[name] = f.read()
    env, frames, execf = texts["RestrictedEnvironment.lua"], texts["RestrictedFrames.lua"], texts["RestrictedExecution.lua"]

    def src(fname, line=None):
        url = blob_url(UI_REPO, UI_REV, f"{RESTRICTED_DIR}/{fname}")
        return f"[{fname}{':' + str(line) if line else ''}]({url}{'#L' + str(line) if line else ''})"

    out = [f"# Secure snippets: what restricted code may call\n\n{NAV}\n\n"
           "Secure handler snippets (the Lua strings run by `SecureHandlerWrapScript`, `_onclick`, "
           "`_onstate-*`, `_childupdate`, `Execute`, ...) run in a restricted environment. This page lists what "
           "that environment contains, read from Blizzard's own source at the pinned revision: "
           f"{src('RestrictedEnvironment.lua')}, {src('RestrictedExecution.lua')} and {src('RestrictedFrames.lua')}. "
           "Anything not listed here is nil inside a snippet. Where a name is an alias for a client API, the "
           "page says whether that API exists on Forever (per wowless).\n\n"
           "Values coming back from these functions are scrubbed: tables are copied into restricted tables, "
           "and anything other than strings, numbers, booleans, nil and frame handles becomes nil.\n\n"]

    # 1. Plain library functions.
    scope = _block(env, r"local RESTRICTED_FUNCTIONS_SCOPE")
    pairs = re.findall(r"^\s*(\w+)\s*=\s*([\w.]+)\s*,", scope, re.M)
    libs = [(k, v) for k, v in pairs if k in ("math", "string")]
    plain = [(k, v) for k, v in pairs if k not in ("math", "string")]
    out.append(f"## Lua functions\n\nFrom `RESTRICTED_FUNCTIONS_SCOPE` in {src('RestrictedEnvironment.lua')}:\n\n")
    for k, v in libs:
        out.append(f"* `{k}`: the whole `{v}` library table (read-only copy).\n")
    out.append("* " + ", ".join(code(k) if k == v else f"{code(k)} (= `{v}`)" for k, v in plain) + "\n\n")

    rglobals = re.findall(r"^\s*(\w+)\s*=\s*(rtable\.\w+)\s*,", _block(execf, r"local LOCAL_Restricted_Global_Functions"), re.M)
    tbl = re.findall(r"^\s*(\w+)\s*=\s*(rtable\.\w+)\s*,", _block(execf, r"local LOCAL_Table_Namespace"), re.M)
    out.append(f"Restricted-table helpers from {src('RestrictedExecution.lua')} (snippets cannot use plain tables; "
               "these work on restricted tables):\n\n")
    out.append("* " + ", ".join(f"{code(k)} (= `{v}`)" for k, v in rglobals) + "\n")
    if tbl:
        out.append("* `table.` " + ", ".join(f"{code(k)} (= `{v}`)" for k, v in tbl) + "\n")
    out.append("\n")

    # 2. Macro-conditional style functions copied straight from _G.
    direct = re.findall(r'"(\w+)"', _block(env, r"local DIRECT_MACRO_CONDITIONAL_NAMES"))
    out.append(f"## Game-state functions (direct)\n\nCopied from the global environment by name "
               f"(`DIRECT_MACRO_CONDITIONAL_NAMES`). They behave exactly like the normal API:\n\n")
    out.append("| Snippet name | Client API |\n|---|---|\n")
    for n in direct:
        out.append(f"| {code(n)} | {api_mark(n, apis)} |\n")
    out.append("\n")

    # 3. ENV aliases and wrappers.
    out.append("## Game-state functions (wrapped)\n\nDefined on `ENV` and wrapped so their results are scrubbed.\n\n")
    out.append("| Snippet name | What it calls |\n|---|---|\n")
    for n, target in re.findall(r"^ENV\.(\w+)\s*=\s*([\w.]+)\s*;", env, re.M):
        out.append(f"| {code(n)} | {api_mark(target, apis)} |\n")
    wrapped = list(_lua_functions(env, r"ENV\."))
    for n, params, body, line in wrapped:
        calls = sorted({c for c in CALL_RE.findall(body.split("\n", 1)[1] if "\n" in body else "")
                        if c not in NOT_API and not c.startswith("_G")})
        outbound = re.findall(r"_G\.(\w+)\(", body)
        what = ", ".join(api_mark(c, apis) for c in calls)
        if outbound:
            what = ", ".join(f"global Lua function {code(o)}" for o in outbound) + ((", " + what) if what else "")
        out.append(f"| {code(f'{n}({params})')} | {what or 'see source'} ({src('RestrictedEnvironment.lua', line)}) |\n")
    out.append("\n<details><summary>Source of the wrapped functions</summary>\n\n```lua\n")
    out.append("\n\n".join(b for _, _, b, _ in wrapped))
    out.append("\n```\n\n</details>\n\n")

    # 4. Frame handle methods.
    sections = []
    current = "Methods"
    lines = frames.split("\n")
    pending_header = False
    for i, line in enumerate(lines):
        if re.match(r"^-{20,}$", line):
            pending_header = True
            continue
        if pending_header:
            m = re.match(r"^--\s*(.+)$", line)
            if m:
                current = m.group(1).strip().strip('"').replace('"', "")
            pending_header = False
        m = re.match(r"^function HANDLE:(\w+)\(([^)]*)\)", line)
        if m:
            sections.append((current, m.group(1), m.group(2).strip(), i + 1))
    bodies = {n: b for n, _, b, _ in _lua_functions(frames, r"HANDLE:")}
    out.append(f"## Frame handle methods\n\nFrames reach snippets as handles (`self`, `owner`, `control`, "
               f"`self:GetFrameRef(...)`). From {src('RestrictedFrames.lua')}, a handle has exactly these "
               f"methods ({len(sections)}). In combat most of them only work on protected frames; "
               "`GetName`, `GetObjectType`, `IsObjectType` and `IsProtected` work on any handle.\n\n")
    by_group = defaultdict(list)
    order = []
    for group, n, params, line in sections:
        if group not in by_group:
            order.append(group)
        by_group[group].append((n, params, line))
    for group in order:
        out.append(f"### {group}\n\n| Method | Source |\n|---|---|\n")
        for n, params, line in by_group[group]:
            out.append(f"| {code(f'handle:{n}({params})')} | {src('RestrictedFrames.lua', line)} |\n")
        out.append("\n")
    out.append("<details><summary>Source of the handle methods</summary>\n\n```lua\n")
    out.append("\n\n".join(bodies[n] for _, n, _, _ in sections if n in bodies))
    out.append("\n```\n\n</details>\n")
    p = site.page("secure-snippets.md", "Secure snippets")
    p.add("".join(out))
    return {"plain": len(plain) + len(libs), "rtable": len(rglobals) + len(tbl), "direct": len(direct),
            "wrapped": len(re.findall(r"^ENV\.(\w+)\s*=", env, re.M)) + len(wrapped), "handle": len(sections),
            "missing": [n for n in direct if n not in apis]}


# --------------------------------------------------------------------------------------------
# README

GLOSS = {
    # Blizzard function flags
    "SecretArguments": "Whether secret values may be passed as arguments: `AllowedWhenUntainted` (only from secure, "
                       "untainted code), `AllowedWhenTainted` (from any code), `NotAllowed` (never).",
    "HasRestrictions": "The function is restricted for addon code in some situations.",
    "IsProtectedFunction": "Protected: calls from tainted (addon) code are blocked.",
    "MayReturnNothing": "Can return no values at all, not even nil.",
    "SecretReturns": "Return values are secret values (opaque to tainted code).",
    "ReturnsNeverSecret": "Return values are never secret.",
    "SecretReturnsForAspect": "Returns are secret when the object has the listed secret aspect(s).",
    "SecretArgumentsAddAspect": "Passing a secret argument gives the object the listed secret aspect(s).",
    "ChecksForbiddenAspects": "Checks the listed forbidden aspect on the named argument before running.",
    "AddsForbiddenAspects": "Adds the listed forbidden aspect to the named argument.",
    "SecureHooksAllowed": "`false`: `hooksecurefunc` cannot hook this function.",
    "Environment": "`SecureOnly`: exists only in the secure environment.",
    "ConstSecretAccessor": "",
    # argument / field flags
    "NeverSecret": "This value is never secret.",
    "StrideIndex": "This value and the ones after it repeat as a group.",
    "ConditionalSecret": "This value is secret only under some conditions.",
    "SecretValue": "This value is a secret value.",
    # wowless
    "protected": "wowless marks the function protected (secure code only).",
    "secureonly": "wowless lists it only for the secure environment; addon code cannot see it.",
    "platform": "Only exists on that platform.",
    "mayreturnnothing": "Can return no values at all (wowless's copy of `MayReturnNothing`).",
    "instride": "The last N arguments may repeat.",
    "outstride": "The last N returns may repeat.",
    "stride": "The last N payload values may repeat.",
}


def build_readme(site, ctx):
    bz, apis, events = ctx["bz"], ctx["apis"], ctx["events"]
    L = []
    L.append("# Blizzard Lua API on WoW Forever\n\n")
    L.append("**Generated file, do not edit.** Rebuild it with `python tools/make_api_docs.py` "
             "(needs Python 3 and PyYAML; downloads go to `tools/.api_cache/`, which should stay out of git; "
             "`--offline` reuses the cache).\n\n")
    L.append("This is a reference of what the WoW Forever client lets addon code call, built from three pinned sources:\n\n")
    L.append(f"1. **Which functions, events and CVars exist on Forever:** wowless's product data for `wowf`, "
             f"[{WOWLESS_DIR}]({blob_url(WOWLESS_REPO, WOWLESS_REV, WOWLESS_DIR)}) at "
             f"`{WOWLESS_REV}` (`apis.yaml`, `events.yaml`, `cvars.yaml`).\n")
    L.append(f"2. **Descriptions, types and flags:** Blizzard's generated API docs, "
             f"[{DOC_DIR}]({blob_url(UI_REPO, UI_REV, DOC_DIR)}) in {UI_REPO} at `{UI_REV}` "
             f"({ctx['doc_files']} files).\n")
    L.append(f"3. **Secure snippet environment:** [{RESTRICTED_DIR}]({blob_url(UI_REPO, UI_REV, RESTRICTED_DIR)}) at the "
             f"same revision ({', '.join(RESTRICTED_FILES)}).\n\n")
    L.append("Blizzard's docs describe the retail client; only functions wowless lists for Forever appear on the "
             "namespace and global pages. When both sources describe a signature, Blizzard's is shown (it has "
             "types and notes) and any disagreement with wowless's argument names is called out.\n\n")

    L.append("## Summary\n\n")
    total = len(apis)
    documented = sum(1 for f in apis if f in bz.funcs)
    L.append(f"* Functions on Forever: **{total}** ({documented} documented by Blizzard, "
             f"{total - documented} not, of which {ctx['no_sig']} have no known signature)\n")
    L.append(f"* Functions in Blizzard's docs that Forever does not have: **{len(ctx['bz_only'])}** "
             "([list](#documented-by-blizzard-but-not-on-forever))\n")
    L.append(f"* Events on Forever: **{len(events)}** ({ctx['ev_documented']} documented by Blizzard); "
             f"Blizzard events missing on Forever: {len(ctx['ev_bz_only'])}\n")
    L.append(f"* CVars on Forever: **{ctx['cvar_count']}**\n")
    L.append(f"* Widget and object methods in Blizzard's docs (not verified on Forever): {ctx['object_count']}\n\n")

    L.append("## Pages\n\n")
    L.append("* [Events](events.md)\n* [CVars](cvars.md)\n* [Secure snippets](secure-snippets.md): what restricted "
             "snippets may call\n")
    for title, parts in (("Shared types", ctx["types_parts"]), ("Widget and object methods", ctx["object_parts"])):
        L.append(f"* {title}: " + " · ".join(
            f"[{code(a)} to {code(b)}]({f})" if (a or b) else f"[{f}]({f})" for f, a, b in parts) + "\n")
    L.append("\n### Functions by namespace\n\n| Namespace | On Forever | Documented | Undocumented |\n|---|---|---|---|\n")
    for ns, parts, n, d in ctx["fn_index"]:
        if len(parts) == 1:
            link = f"[{code(ns) if not ns.startswith('(') else ns}]({parts[0][0]})"
        else:
            link = (code(ns) if not ns.startswith("(") else ns) + ": " + " · ".join(
                f"[{a} to {b}]({f})" for f, a, b in parts)
        L.append(f"| {link} | {n} | {d} | {n - d} |\n")
    L.append("\n")

    L.append("## Reading an entry\n\n")
    L.append("* Signature: `ret1, ret2 = C_Foo.Bar(arg1, arg2?)`. `?` marks an argument that may be nil (optional) or a "
             "return that may be nil; `...` means the last values repeat.\n")
    L.append("* **Not in Blizzard's docs**: the function exists on Forever but Blizzard's generated docs do not "
             "describe it; the signature, if any, comes from wowless.\n")
    L.append("* `Flags:` come from Blizzard's docs; `Forever (wowless):` flags come from wowless.\n\n")

    L.append("## Flag legend\n\nEvery flag that appears on a Forever function, event, argument or field, with how often. "
             "**Blizzard definition** is the predicate table Blizzard ships in the docs (its kind, what happens when "
             "the condition fails, and its text). **Note** is a short reading of the flag name added by this "
             "generator; where the note column is empty, the name is all there is to go on.\n\n")
    L.append("| Flag | Source | Count | Blizzard definition | Note |\n|---|---|---|---|---|\n")
    for (flag, where), count in sorted(ctx["flag_counts"].items(), key=lambda x: (x[0][1], -x[1], x[0][0])):
        pdef = ""
        if flag in bz.predicates:
            pf, p = bz.predicates[flag]
            bits = [p.get("Type", "")]
            if p.get("FailureMode"):
                bits.append(f"on failure: {p['FailureMode']}")
            pdef = ", ".join(b for b in bits if b)
            if p.get("Documentation"):
                pdef += ". " + esc(doc_text(p["Documentation"]))
        L.append(f"| {code(flag)} | {where} | {count} | {pdef} | {GLOSS.get(flag, '')} |\n")
    L.append("\n")

    L.append("## Documented by Blizzard but not on Forever\n\n")
    L.append(f"{len(ctx['bz_only'])} functions in Blizzard's docs are missing from wowless's Forever list:\n\n")
    L.append(", ".join(code(f) for f in ctx["bz_only"]) + "\n\n")
    if ctx["ev_bz_only"]:
        L.append(f"{len(ctx['ev_bz_only'])} events in Blizzard's docs are missing from Forever: "
                 + ", ".join(code(e) for e in ctx["ev_bz_only"]) + "\n\n")

    L.append("## Coverage and gaps\n\n")
    L.append(f"* Blizzard doc files parsed: {ctx['doc_files'] - len(bz.failed)} of {ctx['doc_files']}"
             + (" (failed: " + ", ".join(f"{code(f)}: {esc(e)}" for f, e in bz.failed) + ")" if bz.failed else "") + "\n")
    if bz.dupes:
        L.append(f"* Names defined twice in Blizzard's docs (first one kept): " +
                 ", ".join(f"{k} {code(n)} in {code(f)}" for k, n, f in bz.dupes) + "\n")
    L.append(f"* Forever functions with no signature anywhere: {ctx['no_sig']} (wowless lists only the name, "
             "and Blizzard's docs do not cover them; test them in game before relying on them)\n")
    L.append(f"* Forever functions whose wowless argument names differ from Blizzard's: {ctx['sig_diffs']}\n")
    L.append("* Widget and object methods are not cross-checked against Forever, since wowless's product "
             "function list does not cover them.\n")
    sec = ctx["secure"]
    L.append(f"* Secure snippets: {sec['plain']} Lua functions and libraries, {sec['rtable']} restricted-table helpers, "
             f"{sec['direct']} direct game-state functions, {sec['wrapped']} wrapped functions, {sec['handle']} frame "
             f"handle methods" + (f"; direct functions missing on Forever: {', '.join(code(x) for x in sec['missing'])}"
                                  if sec["missing"] else "") + "\n")
    p = site.page("README.md", "README")
    p.add("".join(L))


# --------------------------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--offline", action="store_true", help="use only cached downloads")
    args = ap.parse_args()

    wl_paths, doc_paths, rpaths = fetch_all(args.offline)
    apis = load_yaml(wl_paths["apis.yaml"])
    events = load_yaml(wl_paths["events.yaml"])
    cvars = load_yaml(wl_paths["cvars.yaml"])
    bz = Blizzard(doc_paths)
    types = Types(bz)
    site = Site()

    fn_index, placed, ns_pages = build_function_pages(site, bz, apis, events, types)
    ev_parts, ev_documented = build_event_pages(site, bz, events, types, ns_pages)
    types_parts = build_types_pages(site, bz, types, placed)
    object_parts, object_count = build_object_pages(site, bz, types)
    cvar_count, _ = build_cvars_page(site, cvars)
    secure = build_secure_page(site, rpaths, apis)

    flag_counts = Counter()
    sig_diffs = 0
    for full, w in apis.items():
        w = w or {}
        for k in WOWLESS_FLAG_KEYS:
            if w.get(k):
                flag_counts[(k, "wowless function")] += 1
        if full not in bz.funcs:
            continue
        _, f = bz.funcs[full]
        for k in f:
            if k not in FUNC_BASE_KEYS:
                flag_counts[(k, "function")] += 1
        for a in (f.get("Arguments") or []) + (f.get("Returns") or []):
            for k, v in a.items():
                if k not in FIELD_BASE_KEYS and v:
                    flag_counts[(k, "argument/return")] += 1
        if "inputs" in w and [str(a.get("name") or "?") for a in w.get("inputs") or []] != \
                [a["Name"] for a in f.get("Arguments") or []]:
            sig_diffs += 1
    for name, w in events.items():
        for k in WOWLESS_EVENT_FLAG_KEYS:
            if (w or {}).get(k):
                flag_counts[(k, "wowless event")] += 1
        if name in bz.events:
            for k in bz.events[name][1]:
                if k not in EVENT_BASE_KEYS:
                    flag_counts[(k, "event")] += 1
    for _, t in bz.tables.values():
        for f in t.get("Fields") or []:
            for k, v in f.items():
                if k not in FIELD_BASE_KEYS and v:
                    flag_counts[(k, "structure field")] += 1

    ctx = {
        "bz": bz, "apis": apis, "events": events,
        "doc_files": len(doc_paths),
        "no_sig": sum(1 for f, w in apis.items() if f not in bz.funcs and not ("inputs" in (w or {}) or "outputs" in (w or {}))),
        "bz_only": sorted((f for f in bz.funcs if f not in apis), key=str.lower),
        "ev_bz_only": sorted(e for e in bz.events if e not in events),
        "ev_documented": ev_documented,
        "cvar_count": cvar_count, "object_count": object_count,
        "types_parts": types_parts, "object_parts": object_parts, "fn_index": fn_index,
        "flag_counts": flag_counts, "sig_diffs": sig_diffs, "secure": secure,
    }
    build_readme(site, ctx)

    rendered = site.render()
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(OUT):
        if name.endswith(".md") and name not in rendered:
            os.remove(os.path.join(OUT, name))
    for name, text in rendered.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(text.rstrip() + "\n")
    biggest = max(rendered, key=lambda n: len(rendered[n].encode("utf-8")))
    print(f"wrote {len(rendered)} pages to {os.path.relpath(OUT, ROOT)} "
          f"(largest {biggest}: {len(rendered[biggest].encode('utf-8')) // 1024} KB)")
    print(f"functions on Forever {len(apis)}, documented {sum(1 for f in apis if f in bz.funcs)}, "
          f"Blizzard-only {len(ctx['bz_only'])}; events {len(events)}; cvars {cvar_count}; "
          f"doc files parsed {len(doc_paths) - len(bz.failed)}/{len(doc_paths)}")


if __name__ == "__main__":
    main()
