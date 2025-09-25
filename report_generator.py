"""Generate a simple Markdown report from results"""
from datetime import datetime
import json, pathlib

def make_markdown_report(results, out_path):
    lines = []
    lines.append(f"# Scan report for {results.get('url')}") 
    lines.append('')
    lines.append(f"**Scanned at:** {datetime.utcnow().isoformat()} UTC")
    lines.append('')
    lines.append(f"- HTTP status: {results.get('status_code')}")
    lines.append(f"- Server header: {results.get('header_analysis',{}).get('server')}")
    lines.append('')
    lines.append('## Missing security headers')
    missing = results.get('header_analysis',{}).get('missing_security_headers',[])
    if missing:
        for h in missing:
            lines.append(f"- {h}")
    else:
        lines.append('- None detected')
    lines.append('')
    lines.append('## Forms found')
    forms = results.get('forms',[])
    if forms:
        for f in forms:
            lines.append(f"- action: `{f.get('action')}`, method: `{f.get('method')}`, inputs: {len(f.get('inputs',[]))}")
    else:
        lines.append('- No forms detected')
    lines.append('')
    lines.append('## Cookies')
    cookies = results.get('cookies', {})
    if cookies:
        for k,v in cookies.items():
            lines.append(f"- {k}: {v}")
    else:
        lines.append('- No cookies set or accessible via requests library')
    # Write
    out_path = pathlib.Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text('\n'.join(lines), encoding='utf-8')
    # Also save JSON copy next to it
    json_path = out_path.with_suffix('.json')
    json_path.write_text(json.dumps(results, indent=2), encoding='utf-8')
