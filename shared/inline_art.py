"""Paste the parts of shared/art.css a page uses into its <style>, in place of the /*@ART@*/ marker.
Usage: python3 shared/inline_art.py concept-1-watercolor.html   (run from the previews folder)
Run it again after any edit: it re-inlines between the markers and drops art the page no longer uses.
Always kept: the base rules (.art and .logo). Kept when the page mentions the class anywhere
outside the art block: every .art-NAME and .logo-NAME rule."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent
art = (root / "art.css").read_text()
rules = re.findall(r"[^{}]+\{[^{}]*\}", art)
for name in sys.argv[1:]:
    p = pathlib.Path(name); s = p.read_text()
    outside = re.sub(r"/\*@ART-START@\*/.*?/\*@ART-END@\*/", "", s, flags=re.S)
    keep = []
    for r in rules:
        sel = r.split("{", 1)[0].strip()
        m = re.match(r"^(?:/\*.*?\*/\s*)?\.((?:art|logo)-[a-z0-9-]+)$", sel, re.S)
        if m and m.group(1) not in outside:
            continue
        keep.append(r.strip())
    block = "/*@ART-START@*/\n" + "\n".join(keep) + "\n/*@ART-END@*/"
    if "/*@ART-START@*/" in s:
        s = re.sub(r"/\*@ART-START@\*/.*?/\*@ART-END@\*/", lambda m: block, s, flags=re.S)
    elif "/*@ART@*/" in s:
        s = s.replace("/*@ART@*/", block, 1)
    else:
        sys.exit(f"{name}: no /*@ART@*/ marker in its <style>")
    p.write_text(s)
    used = [re.match(r"\.([a-z0-9-]+)", r.split("{")[0].strip().split("*/")[-1].strip()).group(1) for r in keep]
    print(name, "art inlined:", " ".join(used), f"({len(block)//1024} KB)")
