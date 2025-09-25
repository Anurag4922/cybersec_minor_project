#!/usr/bin/env python3
"""Simple Web Recon & Security Posture Scanner (non-exploitative)"""
import argparse, os, json, pathlib
from utils import fetch_url, analyze_headers_and_cookies, find_forms
from report_generator import make_markdown_report

def scan_target(url, out_dir):
    print(f"Scanning {url} ...")
    resp = fetch_url(url)
    if resp is None:
        print(f"Failed to fetch {url}")
        return None
    results = {}
    results['url'] = url
    results['status_code'] = resp.status_code
    results['headers'] = dict(resp.headers)
    results['cookies'] = resp.cookies.get_dict()
    results['forms'] = find_forms(resp.text, url)
    results['header_analysis'] = analyze_headers_and_cookies(resp.headers, resp.cookies)
    # Save JSON
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    host = url.replace('://', '_').replace('/', '_')
    json_path = out_dir / f"{host}_results.json"
    with json_path.open('w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)
    # Create markdown report
    md_path = out_dir / f"{host}_report.md"
    make_markdown_report(results, md_path)
    print(f"Saved report: {md_path}")
    return results

def main():
    parser = argparse.ArgumentParser(description='Web Recon & Security Posture Scanner (authorized use only)')
    parser.add_argument('--target', required=False, help='Single target URL to scan')
    parser.add_argument('--targets-file', default='example_targets.txt', help='File with newline-separated targets')
    parser.add_argument('--out', default='reports', help='Output folder for reports')
    args = parser.parse_args()
    targets = []
    if args.target:
        targets = [args.target]
    else:
        try:
            with open(args.targets_file, 'r') as f:
                for line in f:
                    line=line.strip()
                    if line and not line.startswith('#'):
                        targets.append(line)
        except FileNotFoundError:
            print('No targets file found and no --target provided. Exiting.')
            return
    for t in targets:
        scan_target(t, args.out)

if __name__ == '__main__':
    main()
